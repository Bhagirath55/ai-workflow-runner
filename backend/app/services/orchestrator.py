from backend.app.services.minimax import run_minimax
from backend.app.services.devstrall import run_devstrall


async def run_workflow(prompt: str) -> dict:
    """
    Automatic AI workflow with fallback:
    - MiniMax M2 (primary)
    - DevStral Small 2 (refiner or fallback)
    """

    minimax_text = await run_minimax(prompt)

    # MiniMax failed → fallback
    if "MINIMAX" in minimax_text and "UNAVAILABLE" in minimax_text:
        final_text = await run_devstrall(prompt)
        return {
            "final_output": final_text,
            "execution": {
                "minimax": "failed",
                "devstral": "fallback"
            }
        }

    # Normal path
    final_text = await run_devstrall(minimax_text)
    return {
        "final_output": final_text,
        "execution": {
            "minimax": "success",
            "devstral": "refinement"
        }
    }
