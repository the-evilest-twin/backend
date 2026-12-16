from fastapi import APIRouter

router = APIRouter()

@router.get("/test/")
async def AiTest():
    return "This is a test endpoint for the AiRouter."