from fastapi import  HTTPException

from app.repositories import folder_repository

def create_folder(db, user, data):
   
    if data.parent_id is not None:
        parent = folder_repository.get_folder(db, data.parent_id, user.id)
        if parent is None:
            raise HTTPException (status_code=404, detail= "parent folder does not exist ")

        if parent.parent_id is not None:
            raise HTTPException( status_code = 422, detail ="Subfolders can only be one level deep")

    return folder_repository.create_folder( db, user.id, data.name, data.parent_id, data.color)
        
def list_folders(db, user):
    """Return all folders of the user."""
    return folder_repository.list_folders(db, user.id)
