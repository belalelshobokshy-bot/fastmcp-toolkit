# Calculator MCP

**An MCP-powered calculator integrated with an LLM through FastAPI.**

Calculator MCP is a Python project demonstrating how Large Language Models (LLMs) can interact with external tools using the **Model Context Protocol (MCP)**.

It provides an asynchronous calculator tool, an MCP client-server integration, an OpenAI-compatible chat API, and an interactive terminal client.

The project focuses on clean architecture, reliable tool execution, input validation, and asynchronous communication.

---

## Architecture

The application follows a modular architecture connecting the user, LLM, MCP client, and external tools.

```text
                  ┌──────────────┐
                  │     User     │
                  └──────┬───────┘
                         │
                         ▼
                ┌─────────────────┐
                │  FastAPI / CLI  │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │    LLM Agent    │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │    MCP Client   │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │    MCP Server   │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Calculator Tool │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │   Tool Result   │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │  LLM Response   │
                └─────────────────┘
```

## Key Features

- **MCP Server:** Exposes calculator functionality through the Model Context Protocol.
- **Asynchronous Tool Execution:** Implements an asynchronous `add` tool.
- **LLM Integration:** Enables the model to discover and invoke external tools.
- **OpenAI-Compatible API:** Provides chat completion endpoints through FastAPI.
- **Terminal Client:** Offers an interactive command-line interface for MCP and LLM communication.
- **Input Validation:** Validates numeric inputs and rejects invalid or non-finite values.
- **Configuration Management:** Uses Pydantic-based settings and environment variables.
- **Error Handling:** Provides structured handling of validation and execution errors.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastMCP | MCP server and tool implementation |
| MCP Python SDK | Client-server communication |
| FastAPI | API development |
| OpenAI SDK | LLM integration |
| Pydantic | Configuration and validation |
| Uvicorn | ASGI application server |
| Pytest | Automated testing |

---

## Installation

### Option 1: Install Directly from GitHub

Install the project using pip:

```bash
pip install git+https://github.com/belalelshobokshy-bot/fastmcp-toolkit.git
```

### Option 2: Clone and Install Locally

```bash
git clone https://github.com/belalelshobokshy-bot/fastmcp-toolkit.git

cd fastmcp-toolkit
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

Install the project with development dependencies:

```bash
pip install -e ".[dev]"
```

---

## Configuration

Create a `.env` file in the project root using `.env.example` as a template.

```dotenv
SOVEREIGNEG_API_KEY=your-api-key
SOVEREIGNEG_BASE_URL=https://backend.sovereigneg.com/v1
MODEL_NAME=SovereignEG/Qwen3.8-27B-FP8
APP_NAME=calculator-mcp
DEBUG=false
```

### Environment Variables

| Variable | Description |
|---|---|
| `SOVEREIGNEG_API_KEY` | API key for the LLM provider (required) |
| `SOVEREIGNEG_BASE_URL` | LLM provider API endpoint |
| `MODEL_NAME` | Model used by the application |
| `APP_NAME` | Application identifier |
| `DEBUG` | Enables or disables debug mode |

The base URL and model name have defaults defined in `config.py` and can be overridden through environment variables.

---

## Usage

### 1. Start the FastAPI Application

```bash
uvicorn calculator_mcp.api:app --app-dir src --host 127.0.0.1 --port 8000 --reload
```

The application will be available at:

- **API Base URL:** http://127.0.0.1:8000
- **Swagger Documentation:** http://127.0.0.1:8000/docs

### 2. Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Application health check |
| GET | `/v1/models` | Available model information |
| POST | `/v1/chat/completions` | OpenAI-compatible chat completion |

### 3. Send a Chat Request

Example using PowerShell:

```powershell
$body = @{
    messages = @(
        @{
            role = "user"
            content = "What is 12 plus 30 plus 8?"
        }
    )
} | ConvertTo-Json -Depth 5

Invoke-RestMethod `
    -Uri "http://127.0.0.1:8000/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

### 4. Run the MCP Server Independently

```bash
python -m calculator_mcp.server
```

The server communicates through **Standard Input/Output (stdio)**.

### 5. Run the Interactive Terminal Client

```bash
python -m calculator_mcp.agent
```

The terminal client discovers the available MCP `add` tool and enables the configured LLM to invoke it through an interactive chat session.

---

## Project Structure

```text
calculator-mcp/
│
├── src/
│   └── calculator_mcp/
│       ├── api.py
│       ├── agent.py
│       ├── client.py
│       ├── config.py
│       ├── server.py
│       │
│       ├── core/
│       │   ├── exceptions.py
│       │   └── registry.py
│       │
│       ├── services/
│       │   ├── add_services.py
│       │   └── validation_service.py
│       │
│       └── tools/
│           ├── __init__.py
│           └── arithmetic.py
│
├── tests/
│   ├── test_arithmetic.py
│   └── test_model_connection.py
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Testing

Run the automated test suite:

```bash
pytest
```

Generate a test coverage report:

```bash
pytest --cov=calculator_mcp --cov-report=term-missing
```

---

## Engineering Concepts

This project demonstrates practical implementation of:

- Model Context Protocol fundamentals.
- MCP client-server communication.
- LLM function and tool calling.
- Asynchronous Python programming.
- API development with FastAPI.
- Modular application architecture.
- Input validation and error handling.
- Environment-based configuration.
- Automated testing with Pytest.

## Roadmap

Potential future improvements:

- [ ] Introduce additional calculator operations.
- [ ] Support multiple MCP tools.
- [ ] Integrate multiple MCP servers.
- [ ] Add support for additional LLM providers.
- [ ] Expand test coverage.
- [ ] Improve observability and execution logging.

---

## License

Distributed under the **MIT License**. See the `LICENSE` file for more information.

## Author

**Belal El-Shobokshy**

- GitHub: [@belalelshobokshy-bot](https://github.com/belalelshobokshy-bot)

---

*Built to explore practical LLM tool integration using the Model Context Protocol.*
