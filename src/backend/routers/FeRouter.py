from fastapi import APIRouter

router = APIRouter()

@router.get("/test/")
async def FeTest():
    return "This is a test endpoint for the FeRouter."