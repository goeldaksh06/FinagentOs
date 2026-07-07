from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def root():
    return {
        "message": "Welcome to FinAgent OS 🚀",
        "status": "running",
    }


@router.get("/health")
async def health():
    return {
        "status": "healthy",
    }