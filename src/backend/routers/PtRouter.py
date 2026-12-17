from fastapi import APIRouter

from backend.contracts.state import State

router = APIRouter()

@router.get("/pt/test", tags=["Physical twin endpoints"], summary="Test endpoint for the PtRouter")
async def PtTest():
    return "Ping! This is a test endpoint for the PtRouter. (will be deprecated in the future)"

