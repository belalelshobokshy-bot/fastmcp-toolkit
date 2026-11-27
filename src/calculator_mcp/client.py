from openai import OpenAI

from calculator_mcp.config import Settings

settings = Settings()


def chat(message: str) -> str:
    if (
        not settings.SOVEREIGNEG_BASE_URL
        or settings.SOVEREIGNEG_API_KEY is None
        or not settings.MODEL_NAME
    ):
        raise RuntimeError(
            "Set SOVEREIGNEG_BASE_URL, SOVEREIGNEG_API_KEY, and MODEL_NAME "
            "to use the model connection."
        )

    client = OpenAI(
        base_url=settings.SOVEREIGNEG_BASE_URL,
        api_key=settings.SOVEREIGNEG_API_KEY.get_secret_value(),
    )
    response = client.chat.completions.create(
        model=settings.MODEL_NAME,
        messages=[{"role": "user", "content": message}],
        max_tokens=None,
        reasoning_effort="medium",
        temperature=1,
        extra_body={"include_reasoning": False},
    )

    return response.choices[0].message.content or ""
