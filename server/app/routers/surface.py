from fastapi import APIRouter, UploadFile, File
from typing import Dict

from ..services.cv_service import CourtClassifier

router = APIRouter()

classifier = CourtClassifier()


@router.post("/classify")
async def classify_surface(image: UploadFile = File(...)) -> Dict[str, str]:
    """Accept an uploaded image and return the classified surface type."""
    data = await image.read()
    surface_type = classifier.classify_surface_from_texture(data)
    return {"surface_type": surface_type}
