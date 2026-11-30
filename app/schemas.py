import uuid 
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes = True)

    id:     uuid.UUID
    email:  str
    name:   str 

class FolderCreate(BaseModel):
    
    name:        str = Field(min_length = 1, max_length = 100)
    parent_id:   uuid.UUID | None = None 
    color:       str | None = None

class FolderRead(BaseModel):
    model_config = ConfigDict(from_attributes= True)

    id:         uuid.UUID
    name:       str 
    color:      str | None = None
    cover:      str | None = None
    parent_id:  uuid.UUID | None = None
    created_at: datetime


