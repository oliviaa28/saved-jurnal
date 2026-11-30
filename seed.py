"""Create a test user for local development.

the script is idempotent

"""

from app.database import SessionLocal
from app.models import User 
from sqlalchemy import select 
from app.config import TEST_EMAIL


"""Return the test user, creating it first if it does not exist."""
with SessionLocal() as db:
    usr = db.scalars( select(User).where(User.email ==TEST_EMAIL)).first()
    
    if usr is None:
        usr = User()
        usr.password_hash = "false"
        usr.name ="fake_username"
        usr.email = TEST_EMAIL

        db.add(usr)
        db.commit()
        db.refresh(usr)

    print( usr.id)
