import json
import os
import sys
import time
import uuid
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from openai import AsyncOpenAI

from calculator_mcp.config import Settings

settings = Settings()

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_ID = "calculator-agent"

model_client = AsyncOpenAI(
    base_url=settings.SOVEREIGNEG_BASE_URL,
    api_key=settings.SOVEREIGNEG_API_KEY.get_secret_value(),
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    env = os.environ.copy()
    env["PYTHONPATH"] = (
        str(PROJECT_ROOT / "src") + os.pathsep + env.get("PYTHONPATH", "")
    )

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "calculator_mcp.server"],
        env=env,
        cwd=str(PROJECT_ROOT),
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            mcp_tools = await session.list_tools()

            app.state.mcp_session = session
            app.state.tools = [
                {
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description or "",
                        "parameters": tool.inputSchema,
                    },
                }
                for tool in mcp_tools.tools
            ]

            yield


app = FastAPI(
    title="Calculator MCP AI API",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/v1/models")
async def list_models():
    return {
        "object": "list",
        "data": [
            {
                "id": MODEL_ID,
                "object": "model",
                "created": int(time.time()),
                "owned_by": "calculator-mcp",
            }
        ],
    }


async def run_agent(messages: list, tools: list) -> tuple[str, list]:
    messages = list(messages)
    tools_used = []

    for _ in range(5):
        response = await model_client.chat.completions.create(
            model=settings.MODEL_NAME,
            messages=messages,
            tools=tools,
            tool_choice="auto",
            max_tokens=None,
            reasoning_effort="medium",
            temperature=1,
            extra_body={"include_reasoning": True},
        )

        assistant_message = response.choices[0].message

        messages.append(assistant_message.model_dump(exclude_none=True))

        if not assistant_message.tool_calls:
            return assistant_message.content or "", tools_used

        for tool_call in assistant_message.tool_calls:
            name = tool_call.function.name

            try:
                arguments = json.loads(tool_call.function.arguments)

                available_tools = {tool["function"]["name"] for tool in tools}

                if name not in available_tools:
                    raise ValueError("Unknown tool")

                result = await app.state.mcp_session.call_tool(
                    name,
                    arguments,
                )

                result_text = "\n".join(
                    block.text for block in result.content if hasattr(block, "text")
                )

                if result.isError:
                    result_text = f"Tool error: {result_text}"

                tools_used.append(name)

            except Exception as exc:
                result_text = f"Tool execution failed: {exc}"

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result_text,
                }
            )

    raise RuntimeError("Maximum tool-calling rounds reached")


@app.post("/v1/chat/completions")
async def chat_completions(request: Request):
    body = await request.json()

    messages = body.get("messages")

    if not isinstance(messages, list) or not messages:
        raise HTTPException(
            status_code=400,
            detail="messages must be a non-empty list",
        )

    try:
        reply, _ = await run_agent(
            messages,
            app.state.tools,
        )

        response_id = f"chatcmpl-{uuid.uuid4().hex}"
        created = int(time.time())

        if body.get("stream", False):

            async def stream_response():
                chunk = {
                    "id": response_id,
                    "object": "chat.completion.chunk",
                    "created": created,
                    "model": MODEL_ID,
                    "choices": [
                        {
                            "index": 0,
                            "delta": {"role": "assistant", "content": reply},
                            "finish_reason": None,
                        }
                    ],
                }

                yield f"data: {json.dumps(chunk)}\n\n"

                final_chunk = {
                    "id": response_id,
                    "object": "chat.completion.chunk",
                    "created": created,
                    "model": MODEL_ID,
                    "choices": [
                        {
                            "index": 0,
                            "delta": {},
                            "finish_reason": "stop",
                        }
                    ],
                }

                yield f"data: {json.dumps(final_chunk)}\n\n"
                yield "data: [DONE]\n\n"

            return StreamingResponse(
                stream_response(),
                media_type="text/event-stream",
                headers={
                    "Cache-Control": "no-cache",
                    "X-Accel-Buffering": "no",
                },
            )

        return JSONResponse(
            {
                "id": response_id,
                "object": "chat.completion",
                "created": created,
                "model": MODEL_ID,
                "choices": [
                    {
                        "index": 0,
                        "message": {
                            "role": "assistant",
                            "content": reply,
                        },
                        "finish_reason": "stop",
                    }
                ],
                "usage": {
                    "prompt_tokens": 0,
                    "completion_tokens": 0,
                    "total_tokens": 0,
                },
            }
        )

    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Agent error: {exc}",
        ) from exc
