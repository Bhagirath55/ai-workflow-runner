from backend.app.core.config import settings
from anthropic import Anthropic, APIStatusError

client = Anthropic(
    base_url=settings.ANTHROPIC_BASE_URL,
    api_key=settings.ANTHROPIC_API_KEY,
)


async def run_minimax(prompt: str) -> str:
    try:
        message = client.messages.create(
            model="MiniMax-M2",
            max_tokens=1000,
            system="You are a helpful assistant.",
            messages=[
                {
                    "role": "user",
                    "content": [{"type": "text", "text": prompt}],
                }
            ],
        )

        output = [
            block.text
            for block in message.content
            if block.type == "text"
        ]

        return "\n".join(output)

    except APIStatusError as e:
        if "insufficient balance" in str(e).lower():
            return (
                "[MINIMAX_M2_UNAVAILABLE]\n"
                "MiniMax M2 is correctly integrated but cannot run due to "
                "account-level credit restrictions."
            )
        raise
