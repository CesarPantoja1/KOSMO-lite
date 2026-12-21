"""Comprueba el aislamiento de Oracle sin crear contenedores ni leer secretos."""

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_production_isolation() -> None:
    workflow = (ROOT / ".github/workflows/cd.yml").read_text(encoding="utf-8")
    assert "--remove-orphans" not in workflow, "Producción comparte el host con otros proyectos"
    assert "export COMPOSE_REMOVE_ORPHANS=false" in workflow
    config = json.loads(
        subprocess.check_output(
            [
                "docker",
                "compose",
                "-f",
                "docker-compose.observability.yml",
                "-f",
                "deploy/production/compose.oracle.yaml",
                "config",
                "--no-env-resolution",
                "--format",
                "json",
            ],
            cwd=ROOT,
        )
    )
    assert config["name"] == "kosmo-observability"
    network = config["networks"]["default"]
    assert network["external"] and network["name"] == "kosmo-network"
    assert not any(s.get("ports") for s in config["services"].values())
    for service in ("grafana", "prometheus", "tempo", "loki"):
        key = f"{service}_data"
        volume = config["volumes"][key]
        assert volume["external"] and volume["name"] == f"kosmo_{key}"
        assert any(m.get("source") == key for m in config["services"][service]["volumes"])


if __name__ == "__main__":
    test_production_isolation()
