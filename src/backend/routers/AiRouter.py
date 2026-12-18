from fastapi import APIRouter, Request

from backend.contracts.action import Action
from backend.contracts.state import State

router = APIRouter()

@router.get("/ai/test", tags=["AI endpoints"], summary="Test endpoint for the AiRouter")
async def AiTest():
    return "Ping! This is a test endpoint for the AiRouter. (will be deprecated in the future)"

@router.get("/ai/state", tags=["AI endpoints"], summary="Get queued state updates for the AI")
def get_state_for_ai(request: Request) -> list[State]:
    """Returns and clears queued state updates for the AI."""
    return request.app.state.state_queue.get_ai_queue()

@router.post("/ai/action", tags=["AI endpoints"], summary="Post an action from the AI")
def post_action_from_ai(action: Action, request: Request):
    """ Post an action from the AI to the physical robot. """
    request.app.state.action_queue.add_action(action)
    return {"action": action}