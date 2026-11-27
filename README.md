# Calculator MCP

A practical implementation of the **Model Context Protocol (MCP)** that connects a Large Language Model (LLM) with an MCP calculator tool.

The project includes:

- An MCP server exposing an asynchronous `add` calculator tool.
- A FastAPI-compatible OpenAI-style chat API.
- A terminal MCP/LLM chat client.
- Pydantic-based environment configuration.
- Input validation for numeric values and finite results.

## Architecture

```text
User
  |
  v
FastAPI Application
  |
  v
LLM Client
  |
  v
MCP Client
  |
  v
MCP Server
  |
  v
Calculator Tool
  |
  v
Tool Result
  |
  v
LLM Response
```

## Tech Stack

- **Python** – Core programming language.
- **FastMCP** – Building MCP servers and tools.
- **FastAPI** – REST API development.
- **MCP Python SDK** – MCP client-server communication.
- **OpenAI SDK** – LLM integration.
- **Uvicorn** – ASGI server.
- **Pydantic** – Configuration and data validation.

## Features

- MCP server implementation.
- Calculator tool integration.
- LLM-powered tool interaction.
- FastAPI endpoints.
- Structured tool execution.
- Input validation and error handling.
- Asynchronous communication.

## Project Structure

```text
fastmcp-toolkit/
│
calculator-mcp/
├── src/
│   └── calculator_mcp/
│       ├── api.py
│       ├── agent.py
│       ├── client.py
│       ├── config.py
│       ├── server.py
│       ├── core/
│       │   ├── exceptions.py
│       │   └── registry.py
│       ├── services/
│       │   ├── add_services.py
│       │   └── validation_service.py
│       └── tools/
│           ├── __init__.py
│           └── arithmetic.py
│
├── tests/
│   ├── test_arithmetic.py
│   └── test_model_connection.py
├── .env
├── pyproject.toml
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone <repository-url>
cd calculator-mcp
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -e ".[dev]"
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```dotenv
SOVEREIGNEG_API_KEY=your-api-key
SOVEREIGNEG_BASE_URL=https://backend.sovereigneg.com/v1
MODEL_NAME=SovereignEG/Qwen3.8-27B-FP8
APP_NAME=calculator-mcp
DEBUG=false
```

`SOVEREIGNEG_API_KEY` is required. The base URL and model name have defaults in
`src/calculator_mcp/config.py`, but can be overridden through environment variables.

### 5. Run the FastAPI API

```bash
uvicorn calculator_mcp.api:app --app-dir src --host 127.0.0.1 --port 8000 --reload
```

The API starts its own MCP server subprocess and will be available at:

```text
http://127.0.0.1:8000
```

Available endpoints:

- `GET /health`
- `GET /v1/models`
- `POST /v1/chat/completions`
- Swagger UI: `http://127.0.0.1:8000/docs`

Example chat request:

```powershell
$body = @{
  messages = @(
    @{ role = "user"; content = "What is 12 plus 30 plus 8?" }
  )
} | ConvertTo-Json -Depth 5

Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/v1/chat/completions" `
  -Method Post `
  -ContentType "application/json" `
  -Body $body
```

### 6. Run the MCP Server Directly

```bash
python -m calculator_mcp.server
```

This starts the MCP server over stdio.

### 7. Run the Terminal Chat Client

```bash
python -m calculator_mcp.agent
```

The client opens one interactive prompt, discovers the MCP `add` tool, and sends
the request through the configured LLM.

## Testing

Run the test suite using:

```bash
pytest
```

For coverage:

```bash
pytest --cov=calculator_mcp --cov-report=term-missing
```

## Learning Objectives

This project explores:

- How MCP works.
- How to build MCP servers and tools.
- How LLMs interact with external tools.
- How to connect MCP clients and servers.
- How to integrate MCP into a FastAPI application.
- How to structure Python applications for extensibility.

## Future Improvements

- Add more MCP tools.
- Support multiple MCP servers.
- Improve tool discovery and execution.
- Add more LLM providers.
- Expand automated testing.

## License

This project is licensed under the MIT License.