from fastapi import APIRouter, Depends, HTTPException
import bcrypt
from helper import get_db

users_router = APIRouter(prefix="/users", tags=["Users"])

@users_router.get("/")
def get_users(db=Depends(get_db)):
    db.execute("SELECT id, username FROM users")
    return db.fetchall()

@users_router.get("/{user_id}")
def get_user(user_id: int, db=Depends(get_db)):
    db.execute("SELECT id, username FROM users WHERE id = %s", (user_id,))
    user = db.fetchone()
    if not user:
        raise HTTPException(status_code=404)
    return user
 

@users_router.put("/{user_id}/password")
def update_password(user_id: int, new_password: str, db=Depends(get_db)):
    db.execute("SELECT * FROM users WHERE id = %s", (user_id,))
    if not db.fetchone():
        raise HTTPException(status_code=404, detail="identifiant inexistant")
    salt = bcrypt.gensalt
    hashed_pw = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt())
    db.execute("UPDATE users SET password = %s salt = WHERE id = %s", (hashed_pw, user_id), salt)
    db.connection.commit()
    return 