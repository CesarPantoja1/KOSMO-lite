from __future__ import annotations

from unittest.mock import MagicMock

import pytest

from kosmo.infrastructure.llm.pydantic_ai_adapter import PydanticAILLMClient


@pytest.mark.unit
@pytest.mark.asyncio
async def test_run_with_retry_succeeds_first_attempt() -> None:
    client = PydanticAILLMClient(model=MagicMock(), retry_wait_seconds=0.001)
    call_count = 0

    async def _success() -> str:
        nonlocal call_count
        call_count += 1
        return "ok"

    result = await client._run_with_retry(_success)
    assert result == "ok"
    assert call_count == 1


@pytest.mark.unit
@pytest.mark.asyncio
async def test_run_with_retry_recovers_after_transient_error() -> None:
    client = PydanticAILLMClient(model=MagicMock(), retry_wait_seconds=0.001)
    call_count = 0

    async def _transient_fail() -> str:
        nonlocal call_count
        call_count += 1
        if call_count == 1:
            raise RuntimeError("transient network timeout")
        return "recovered"

    result = await client._run_with_retry(_transient_fail)
    assert result == "recovered"
    assert call_count == 2


@pytest.mark.unit
@pytest.mark.asyncio
async def test_run_with_retry_exhausts_attempts_and_reraises() -> None:
    client = PydanticAILLMClient(model=MagicMock(), retry_wait_seconds=0.001)
    call_count = 0

    async def _always_fails() -> str:
        nonlocal call_count
        call_count += 1
        raise ConnectionError("downstream service unreachable")

    with pytest.raises(ConnectionError, match="downstream service unreachable"):
        await client._run_with_retry(_always_fails)

    assert call_count == 2


@pytest.mark.unit
@pytest.mark.asyncio
async def test_run_with_retry_does_not_retry_value_error() -> None:
    client = PydanticAILLMClient(model=MagicMock(), retry_wait_seconds=0.001)
    call_count = 0

    async def _value_error() -> str:
        nonlocal call_count
        call_count += 1
        raise ValueError("invalid prompt parameters")

    with pytest.raises(ValueError, match="invalid prompt parameters"):
        await client._run_with_retry(_value_error)

    # ValueError no debe reintentarse (falla inmediata)
    assert call_count == 1


@pytest.mark.unit
@pytest.mark.asyncio
async def test_complete_records_llm_tokens() -> None:
    from unittest.mock import AsyncMock

    from kosmo.contracts.auth.context import current_user_id
    from kosmo.contracts.llm.ports import PromptTemplate
    from kosmo.contracts.telemetry import set_telemetry_provider
    from tests.unit.test_telemetry import FakeTelemetryProvider

    fake_provider = FakeTelemetryProvider()
    set_telemetry_provider(fake_provider)

    mock_agent = MagicMock()
    mock_run_result = MagicMock()
    mock_run_result.output = "test output"
    mock_run_result.model_name = "test-model"
    mock_usage = MagicMock()
    mock_usage.input_tokens = 10
    mock_usage.output_tokens = 20
    mock_usage.total_tokens = 30
    mock_run_result.usage.return_value = mock_usage
    mock_agent.run = AsyncMock(return_value=mock_run_result)

    client = PydanticAILLMClient(model=MagicMock())
    client._get_agent = MagicMock(return_value=mock_agent)

    token = current_user_id.set("usr_test_llm")
    try:
        response = await client.complete(PromptTemplate(system_prompt="sys", user_prompt="usr"))
        assert response.text == "test output"
        assert response.usage.total_tokens == 30

        assert len(fake_provider.llm_tokens) == 1
        assert fake_provider.llm_tokens[0] == (30, "test-model", "usr_test_llm")
    finally:
        current_user_id.reset(token)
        set_telemetry_provider(None)


@pytest.mark.unit
@pytest.mark.asyncio
async def test_complete_retries_without_temperature_and_remembers() -> None:
    from unittest.mock import AsyncMock

    from pydantic_ai.exceptions import ModelHTTPError

    from kosmo.contracts.llm.ports import PromptTemplate

    mock_agent = MagicMock()
    mock_result = MagicMock()
    mock_result.output = "ok"
    mock_result.model_name = "gpt-6.1-terra"
    mock_usage = MagicMock(input_tokens=5, output_tokens=5, total_tokens=10)
    mock_result.usage.return_value = mock_usage

    temp_err = ModelHTTPError(
        status_code=400,
        model_name="gpt-6.1-terra",
        body={"message": "Unsupported value: 'temperature' does not support 0.3", "param": "temperature"},
    )
    mock_agent.run = AsyncMock(side_effect=[temp_err, mock_result, mock_result])

    client = PydanticAILLMClient(model=MagicMock(), retry_wait_seconds=0.001)
    client._get_agent = MagicMock(return_value=mock_agent)
    prompt = PromptTemplate(system_prompt="sys", user_prompt="usr")

    first = await client.complete(prompt, temperature=0.3, max_tokens=100)
    second = await client.complete(prompt, temperature=0.3, max_tokens=100)

    assert first.text == "ok"
    assert second.text == "ok"
    assert mock_agent.run.await_count == 3
    settings_calls = [c.kwargs["model_settings"] for c in mock_agent.run.await_args_list]
    assert settings_calls[0] == {"temperature": 0.3, "max_tokens": 100}
    assert settings_calls[1] == {"max_tokens": 100}
    assert settings_calls[2] == {"max_tokens": 100}


@pytest.mark.unit
@pytest.mark.asyncio
async def test_stream_typed_retries_without_temperature() -> None:
    from pydantic import BaseModel
    from pydantic_ai.exceptions import ModelHTTPError

    from kosmo.contracts.llm.ports import PromptTemplate

    class Dummy(BaseModel):
        value: str

    mock_streamed = MagicMock()
    mock_streamed.get_output = MagicMock(return_value=None)

    class _FakeStreamCM:
        def __init__(self, should_fail: bool) -> None:
            self._should_fail = should_fail

        async def __aenter__(self) -> MagicMock:
            if self._should_fail:
                raise ModelHTTPError(
                    status_code=400,
                    model_name="claude-sonnet-5-5",
                    body={"message": "temperature is not supported"},
                )
            return mock_streamed

        async def __aexit__(self, *args: object) -> None:
            return None

    calls: list[object] = []

    def _run_stream(_user_prompt: str, *, model_settings: object) -> _FakeStreamCM:
        calls.append(model_settings)
        return _FakeStreamCM(should_fail=len(calls) == 1)

    mock_agent = MagicMock()
    mock_agent.run_stream = _run_stream

    client = PydanticAILLMClient(model=MagicMock())
    client._get_agent = MagicMock(return_value=mock_agent)

    async with client.stream_typed(PromptTemplate(system_prompt="sys", user_prompt="usr"), Dummy, 0.2, 512):
        pass

    assert calls == [{"temperature": 0.2, "max_tokens": 512}, {"max_tokens": 512}]
    assert client._supports_temperature is False


@pytest.mark.unit
@pytest.mark.asyncio
async def test_complete_does_not_disable_temperature_on_other_400() -> None:
    from unittest.mock import AsyncMock

    from pydantic_ai.exceptions import ModelHTTPError

    from kosmo.contracts.llm.ports import PromptTemplate

    mock_agent = MagicMock()
    other_err = ModelHTTPError(
        status_code=400,
        model_name="gpt-6.1-terra",
        body={"message": "context_length_exceeded"},
    )
    mock_agent.run = AsyncMock(side_effect=other_err)

    client = PydanticAILLMClient(model=MagicMock(), retry_wait_seconds=0.001)
    client._get_agent = MagicMock(return_value=mock_agent)

    with pytest.raises(ModelHTTPError):
        await client.complete(PromptTemplate(system_prompt="sys", user_prompt="usr"), temperature=0.3, max_tokens=100)

    assert client._supports_temperature is True


@pytest.mark.unit
@pytest.mark.asyncio
async def test_complete_with_tools_retries_without_temperature_and_disables_reasoning() -> None:
    from unittest.mock import AsyncMock, patch

    from pydantic_ai.exceptions import ModelHTTPError

    from kosmo.contracts.llm.ports import PromptTemplate

    mock_agent = MagicMock()
    mock_result = MagicMock()
    mock_result.output = "done"
    mock_result.model_name = "gpt-6.1-terra"
    mock_result.usage.return_value = MagicMock(input_tokens=5, output_tokens=5, total_tokens=10)

    temp_err = ModelHTTPError(
        status_code=400,
        model_name="gpt-6.1-terra",
        body={"message": "Unsupported value: 'temperature'"},
    )
    reasoning_err = ModelHTTPError(
        status_code=400,
        model_name="gpt-6.1-terra",
        body={"message": "Function tools with reasoning_effort are not supported"},
    )
    mock_agent.run = AsyncMock(side_effect=[temp_err, reasoning_err, mock_result])

    client = PydanticAILLMClient(model=MagicMock(), retry_wait_seconds=0.001)

    async def _handler(_name: str, _args: dict[str, object]) -> str:
        return "ok"

    with patch("kosmo.infrastructure.llm.pydantic_ai_adapter.Agent", return_value=mock_agent):
        text, records = await client.complete_with_tools(
            PromptTemplate(system_prompt="sys", user_prompt="usr"),
            tools=[{"name": "lookup", "description": "desc"}],
            tool_handler=_handler,
            temperature=0.1,
            max_tokens=200,
        )

    assert text == "done"
    assert records == []
    assert [c.kwargs["model_settings"] for c in mock_agent.run.await_args_list] == [
        {"max_tokens": 200, "temperature": 0.1},
        {"max_tokens": 200},
        {"max_tokens": 200, "extra_body": {"reasoning_effort": "none"}},
    ]
