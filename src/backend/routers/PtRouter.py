from fastapi import APIRouter

router = APIRouter()

@router.get("/test/")
async def PtTest():
    return "This is a test endpoint for the PtRouter."