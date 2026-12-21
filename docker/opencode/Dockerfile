# syntax=docker/dockerfile:1.7
# OpenCode is installed while building the image, never during container start.
# Updating it is an explicit reviewed change through OPENCODE_VERSION.
FROM docker:27.5.1-cli@sha256:851f91d241214e7c6db86513b270d58776379aacc5eb9c4a87e5b47115e3065c AS docker-cli

FROM node:22-bookworm-slim

ARG OPENCODE_VERSION=1.19.6
ENV OPENCODE_DISABLE_MODELS_FETCH=1

RUN apt-get update \
 && apt-get install -y --no-install-recommends git ca-certificates python3 ripgrep \
 && rm -rf /var/lib/apt/lists/* \
 && npm install --global --omit=dev "opencode-ai@${OPENCODE_VERSION}" \
 && mkdir -p /home/node/.config/opencode /usr/local/share/kosmo \
 && chown -R node:node /home/node \
 && HOME=/tmp/oc-build OPENCODE_SERVER_PASSWORD=build-only \
    OPENAI_API_KEY=build-only ANTHROPIC_API_KEY=build-only \
    GOOGLE_GENERATIVE_AI_API_KEY=build-only DEEPSEEK_API_KEY=build-only \
    node -e 'const fs=require("node:fs"),{spawn}=require("node:child_process");const p=spawn("opencode",["serve","--hostname","127.0.0.1","--port","4096"],{stdio:"ignore",detached:true});const kill=()=>{try{process.kill(-p.pid,"SIGKILL")}catch{}};const auth="Basic "+Buffer.from("opencode:build-only").toString("base64");(async()=>{try{for(let i=0;i<60;i++){try{const h=await fetch("http://127.0.0.1:4096/health",{headers:{Authorization:auth},signal:AbortSignal.timeout(2000)});if(h.ok){const r=await fetch("http://127.0.0.1:4096/provider",{headers:{Authorization:auth},signal:AbortSignal.timeout(10000)});if(!r.ok)throw new Error("provider "+r.status);const j=await r.json();const keep=new Set(["openai","anthropic","google","deepseek"]);const all=(j.all||[]).filter(e=>keep.has(e.id)).map(e=>({id:e.id,name:e.name,models:e.models}));if(all.length!==keep.size)throw new Error("missing providers: "+all.map(e=>e.id).join(","));fs.writeFileSync("/usr/local/share/kosmo/opencode-catalog.json",JSON.stringify({all}));console.log("catalog written:",all.map(e=>e.id+":"+Object.keys(e.models).length).join(", "));return;}}catch{}await new Promise(r=>setTimeout(r,250));}throw new Error("opencode build probe timeout");}finally{kill();fs.rmSync("/tmp/oc-build",{recursive:true,force:true});}})().then(()=>process.exit(0)).catch(e=>{kill();console.error(e);process.exit(1);});' \
 && chmod 0444 /usr/local/share/kosmo/opencode-catalog.json

# Existing workspaces start the token-savior MCP with uvx. Keep the runtime
# available in both ARM64 (Oracle) and AMD64 (CI) images without downloading
# Python or installing a package at container startup.
COPY --from=ghcr.io/astral-sh/uv:0.12.18 /uv /uvx /usr/local/bin/
COPY --from=docker-cli /usr/local/bin/docker /usr/local/bin/docker
ENV UV_PYTHON_DOWNLOADS=never

COPY start.sh /usr/local/bin/start-opencode
COPY launcher.js /usr/local/bin/opencode-launcher.js
COPY smoke.js /usr/local/bin/opencode-smoke.js
RUN chmod 0555 /usr/local/bin/start-opencode

USER node:node
WORKDIR /workspaces

EXPOSE 4096

ENTRYPOINT ["/usr/local/bin/start-opencode"]
