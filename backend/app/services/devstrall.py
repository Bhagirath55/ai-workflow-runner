from backend.app.core.config import settings
from backend.app.utils.http_client import post

MISTRAL_ENDPOINT = "https://api.mistral.ai/v1/chat/completions"
MODEL_NAME = "labs-devstral-small-2512"

async def run_devstrall(text: str) -> str:
    response = await post(
        url=MISTRAL_ENDPOINT,
        headers={
            "Authorization": f"Bearer {settings.MISTRAL_API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": MODEL_NAME,
            "messages": [
                {"role": "user", "content": text}
            ],
        },
        timeout=settings.REQUEST_TIMEOUT,
    )

    return response["choices"][0]["message"]["content"]
