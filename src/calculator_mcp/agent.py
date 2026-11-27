
import asyncio
import json
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from openai import OpenAI

from calculator_mcp.config import Settings

settings = Settings()

PROJECT_ROOT = Path(__file__).resolve().parents[2]

model_client = OpenAI(
    base_url=settings.SOVEREIGNEG_BASE_URL,
    api_key=settings.SOVEREIGNEG_API_KEY.get_secret_value(),
)


async def main():
    env = os.environ.copy()

    env["PYTHONPATH"] = (
        str(PROJECT_ROOT / "src")
        + os.pathsep
        + env.get("PYTHONPATH", "")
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

            tools = [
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

            print("Connected to MCP Server.")
            print("Available tools:", [tool.name for tool in mcp_tools.tools])

            user_input = input("\nYou: ")

            messages = [
                {"role": "user", "content": user_input}
            ]

            for _ in range(5):
                response = model_client.chat.completions.create(
                    model=settings.MODEL_NAME,
                    messages=messages,
                    tools=tools,
                    tool_choice="auto",
                    max_tokens=None,
                    reasoning_effort="medium",
                    temperature=0.5,
                    extra_body={"include_reasoning": True},
                )

                assistant_message = response.choices[0].message

                messages.append(
                    assistant_message.model_dump(exclude_none=True)
                )

                if not assistant_message.tool_calls:
                    print("\nAssistant:", assistant_message.content)
                    return

                for tool_call in assistant_message.tool_calls:
                    tool_name = tool_call.function.name
                    arguments = json.loads(
                        tool_call.function.arguments
                    )

                    print(f"\nCalling tool: {tool_name}")
                    print("Arguments:", arguments)

                    result = await session.call_tool(
                        tool_name,
                        arguments,
                    )

                    result_text = "\n".join(
                        block.text
                        for block in result.content
                        if hasattr(block, "text")
                    )

                    if result.isError:
                        result_text = f"Tool error: {result_text}"

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result_text,
                    })

            print("Maximum tool-calling rounds reached.")


if __name__ == "__main__":
    asyncio.run(main())
