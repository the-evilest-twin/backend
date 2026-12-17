from fastapi import APIRouter, Request

from backend.contracts.state import State

router = APIRouter()

@router.get("/ai/test", tags=["AI endpoints"], summary="Test endpoint for the AiRouter")
async def AiTest():
    return "Ping! This is a test endpoint for the AiRouter. (will be deprecated in the future)"

@router.get("/ai/state", tags=["AI endpoints"], summary="Get queued state updates for the AI")
def get_state_for_ai(request: Request) -> list[State]:
    """Returns and clears queued state updates for the AI."""
    return request.app.state.event_queue_handler.get_ai_queue()