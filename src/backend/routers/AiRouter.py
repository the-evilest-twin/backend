from fastapi import APIRouter

router = APIRouter()

@router.get("/ai/test")
async def AiTest():
    return "Ping! This is a test endpoint for the AiRouter. (will be deprecated in the future)"