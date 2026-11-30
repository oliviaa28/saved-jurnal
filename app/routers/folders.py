from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models import User
from app.schemas import FolderCreate, FolderRead
from app.services import folder_service

router = APIRouter(prefix="/folders", tags=["folders"])


@router.post("", response_model=FolderRead, status_code=201)
def create_folder(
    data: FolderCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Create a new folder (or subfolder) for the current user."""
    return folder_service.create_folder(db, user, data)


@router.get("", response_model=list[FolderRead])
def list_folders(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Return all folders of the current user."""
    return folder_service.list_folders(db, user)