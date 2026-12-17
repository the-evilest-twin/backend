from fastapi import APIRouter, Request

from backend.contracts.state import State

router = APIRouter()

@router.get("/mock/state", tags=["Mock data endpoints"], summary="Get queued mock state updates")
def get_mock_state(request: Request) -> list[State]:
    """Returns and clears queued mock state updates."""
    return request.app.state.event_queue_handler.get_mock_queue()
