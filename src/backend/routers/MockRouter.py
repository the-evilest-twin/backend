from fastapi import APIRouter, Request

from backend.contracts.action import Action
from backend.contracts.state import State

router = APIRouter()

@router.get("/mock/state", tags=["Mock data endpoints"], summary="Get queued mock state updates")
def get_mock_state(request: Request) -> list[State]:
    """Returns and clears queued mock state updates."""
    return request.app.state.state_queue.get_mock_queue()

@router.get("/mock/action", tags=["Mock data endpoints"], summary="Get queued mock actions")
def get_mock_action(request: Request) -> list[Action]:
    """Returns and clears queued mock actions."""
    return request.app.state.action_queue.get_mock_queue()