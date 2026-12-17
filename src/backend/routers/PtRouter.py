from fastapi import APIRouter, Request

from backend.contracts.state import State

router = APIRouter()

@router.get("/pt/test", tags=["Physical twin endpoints"], summary="Test endpoint for the PtRouter")
async def PtTest():
    return "Ping! This is a test endpoint for the PtRouter. (will be deprecated in the future)"

@router.post("/pt/state", tags=["Physical twin endpoints"], summary="Post a state update from the digital robot")
def post_state(state: State, request: Request):
    """ Post a state update from the digital robot. """
    request.app.state.event_queue_handler.add_state(state)
    return {"state": state}
