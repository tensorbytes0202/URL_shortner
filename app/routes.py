from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas import URLCreate
from app.models import URL
from app.database import get_db

router = APIRouter()


@router.post("/shorten")
def create_short_url(
    request: URLCreate,
    db: Session = Depends(get_db)
):
    
    new_url = URL(
        long_url=request.url
    )

    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    return {
        "id": new_url.id,
        "url": new_url.long_url
    }