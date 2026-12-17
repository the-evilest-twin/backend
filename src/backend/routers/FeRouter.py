from fastapi import APIRouter

from backend.contracts.state import State

router = APIRouter()

@router.get("/fe/test", tags=["Frontend endpoints"], summary="Test endpoint for the FeRouter")
async def FeTest():
    return "Ping! This is a test endpoint for the FeRouter. (will be deprecated in the future)"

@router.get("/pt/state", tags=["Frontend endpoints"], summary="Get the last n state updates from the physical robot")
def get_state(n: int = 1) -> list[State]:
    """ Returns a list of the last n State updates. """
    return [ State(
        timestamp="2026-12-16T14:06:07.735Z",
        rotation_1=0,
        rotation_2=0,
        steer_rotation=0,
        distance=0
    ) ]

@router.post("/pt/state", tags=["Frontend endpoints"], summary="Post a state update from the digital robot")
def post_state(state: State):
    """ Post a state update from the digital robot. """
    return {"state": state}