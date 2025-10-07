from fastapi import APIRouter, UploadFile, File

router = APIRouter()

@router.post("/classify")
async def classify_surface(image: UploadFile = File(...)):
    # Placeholder: call a surface classification service
    return {"status": "classified", "filename": image.filename}
