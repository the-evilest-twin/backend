from fastapi import APIRouter

router = APIRouter()

@router.get("/ai/test", tags=["AI endpoints"], summary="Test endpoint for the AiRouter")
async def AiTest():
    return "Ping! This is a test endpoint for the AiRouter. (will be deprecated in the future)"