from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select 

from app.models import User 
from app.database import get_db
from app.config import TEST_EMAIL

def get_current_user(db: Session = Depends(get_db)):
    '''returns the current user nd it raises an exception if it does not exist'''
    user = db.scalars( select(User).where(User.email == TEST_EMAIL)).first()
    if user is None:
        raise HTTPException(status_code=401, detail= "test user does not exist | run 'python seed.py' to fix")
  
    return user 


