from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas.preference import PreferenceCreate, PreferenceResponse
from app.services.preference_service import register_preference
from app.config.database import get_db

router = APIRouter(
    prefix="/users/{user_id}/preferences",
    tags=["User Preferences"]
)


@router.post("/", response_model=PreferenceResponse)
def create_preference(
        user_id: int,
        preference: PreferenceCreate,
        db: Session = Depends(get_db)
):
    return register_preference(db, user_id, preference)