from fastapi import APIRouter, Request

from backend.contracts.state import State

router = APIRouter()

@router.get("/fe/test", tags=["Frontend endpoints"], summary="Test endpoint for the FeRouter")
async def FeTest():
    return "Ping! This is a test endpoint for the FeRouter. (will be deprecated in the future)"

@router.get("/pt/state", tags=["Frontend endpoints"], summary="Get queued state updates from the physical robot")
def get_state(request: Request) -> list[State]:
    """Returns and clears queued state updates."""
    return request.app.state.event_queue_handler.get_fe_queue()

@router.post("/pt/state", tags=["Frontend endpoints"], summary="Post a state update from the digital robot")
def post_state(state: State):
    """ Post a state update from the digital robot. """
    return {"state": state}