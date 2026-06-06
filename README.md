# Local AI Agent

A simple web-search agent running on a local Ollama model, exposed as a Chat Completions API endpoint.

## How it works

- `main.py` — FastAPI server, exposes `POST /v1/chat/completions`
- `agent.py` — agent definition and agentic loop (OpenAI Agents SDK)
- `search_server.py` — MCP server exposing a `web_search` tool (DuckDuckGo)

`main.py` spawns `search_server.py` automatically on startup. You do not run it separately.

## Requirements

- [Ollama](https://ollama.com) running locally with `gemma4:12b` pulled:
  ```
  ollama pull gemma4:12b
  ```
- [uv](https://docs.astral.sh/uv/) for dependency management

## Setup

```bash
uv sync
```

## Run the agent

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

## Test

Send a query to the agent (server must be running):

```bash
uv run python test_agent.py
```

Test the MCP search server in isolation (no server needed):

```bash
uv run python test_search_mcp.py
```

Or call the endpoint directly:

```bash
curl -X POST http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"messages": [{"role": "user", "content": "What are the BBC headlines today?"}]}'
```
