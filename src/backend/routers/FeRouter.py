from fastapi import APIRouter, Request

from backend.contracts.action import Action
from backend.contracts.action import Action
from backend.contracts.state import State

router = APIRouter()

@router.get("/fe/test", tags=["Frontend endpoints"], summary="Test endpoint for the FeRouter")
async def FeTest():
    return "Ping! This is a test endpoint for the FeRouter. (will be deprecated in the future)"

@router.get("/fe/state", tags=["Frontend endpoints"], summary="Get queued state updates from the physical robot")
def get_state(request: Request) -> list[State]:
    """Returns and clears queued state updates."""
    return request.app.state.state_queue.get_fe_queue()

@router.post("/fe/action", tags=["Frontend endpoints"], summary="Post an action from the frontend")
def post_action_from_fe(action: Action, request: Request):
    """ Post an action from the frontend to the physical robot. """
    request.app.state.action_queue.add_action(action)
    return {"action": action}