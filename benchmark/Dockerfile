FROM node:22-slim
RUN apt-get update \
  && apt-get install -y --no-install-recommends ca-certificates curl git python3 ripgrep \
  && rm -rf /var/lib/apt/lists/*
ARG CLAUDE_VERSION CODEX_VERSION
RUN npm install -g @anthropic-ai/claude-code@$CLAUDE_VERSION @openai/codex@$CODEX_VERSION && npm cache clean --force
COPY proxy.py /proxy.py
RUN useradd --create-home agent && mkdir -p /work /home/agent/.claude /home/agent/.codex/skills \
  && chown -R agent /work /home/agent
USER agent
WORKDIR /work
