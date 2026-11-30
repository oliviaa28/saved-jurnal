
from app.models import Folder
from sqlalchemy import select 

def create_folder(db, user_id, name, parent_id, color):
    '''Creates a folder and returns the folder object for the API '''
   
    folder = Folder()
    folder.user_id = user_id
    folder.name = name
    folder.parent_id = parent_id
    folder.color= color 

    db.add(folder)
    db.commit()
    db.refresh(folder)

    return folder


def get_folder(db, folder_id, user_id):
    '''Searches for a specific folder in the db and returns the folder object or None if it does not exist '''
    folder = db.scalars( select(Folder).where(Folder.id == folder_id, Folder.user_id == user_id)).first()
    return folder  

def list_folders(db, user_id):
    '''Returns a list of all the folders that a user has'''
    folders = db.scalars( select(Folder).where( Folder.user_id == user_id).order_by(Folder.created_at)).all()
    return folders 