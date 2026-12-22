from typing import Annotated
from fastapi import APIRouter, Request
from pydantic import Field
from backend.contracts.action import Action
from backend.contracts.state import State

router = APIRouter()

@router.get("/pt/test", tags=["Physical twin endpoints"], summary="Test endpoint for the PtRouter")
async def PtTest():
    return "Ping! This is a test endpoint for the PtRouter. (will be deprecated in the future)"

@router.post("/pt/state", tags=["Physical twin endpoints"], summary="Post one or more state updates from the physical robot")
def post_state(states: Annotated[list[State], Field(min_length=1)], request: Request):
    """ Post a list of one or more state updates from the physical robot. """
    for state in states:
        request.app.state.state_queue.add_entry(state)
    return {"received": len(states)}

@router.get("/pt/action", tags=["Physical twin endpoints"], summary="Get queued action for the physical robot")
def get_action(request: Request) -> list[Action]:
    """Returns and clears queued actions for the physical robot"""
    return request.app.state.action_queue.get_pt_queue()
