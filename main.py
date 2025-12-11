from fastapi import FastAPI, Depends, HTTPException
import mysql.connector
from mysql.connector import Error
import os 
from fastapi import APIRouter, Depends, HTTPException
from helper import get_db
import uvicorn
from typing import List
# from pydantic import BaseModel

import bcrypt

app = FastAPI(title="API MariaDB")
os_host=os.getenv("DB_HOST")

articles_router = APIRouter(prefix="/articles", tags=["Articles"])

@articles_router.get("/")
def get_articles(db=Depends(get_db)):
    db.execute("SELECT * FROM articles")
    result = db.fetchall()
    return result

@articles_router.get("/{article_id}")
def get_article(article_id: int, db=Depends(get_db)):
    db.execute("SELECT * FROM articles WHERE id = %s", (article_id,))
    article = db.fetchone()
    if not article:
        raise HTTPException(status_code=404)
    return article

@articles_router.put("/{article_id}")
def update_article(article_id: int, title: str, db=Depends(get_db)):
    db.execute("SELECT * FROM articles WHERE id = %s", (article_id,))
    article = db.fetchone()
    if not article:
        raise HTTPException(status_code=404)
    if title:
        db.execute("UPDATE articles = %s WHERE id = %s", (title, article_id))
    db.connection.commit()
    return ("Article modifié")

@articles_router.delete("/{article_id}")
def delete_article(article_id: int, db=Depends(get_db)):
    db.execute("SELECT * FROM articles WHERE id = %s", (article_id,))
    article = db.fetchone()
    if not article:
        raise HTTPException(status_code=404)
    db.execute("DELETE FROM articles WHERE id = %s", (article_id,))
    db.connection.commit()
    return ("Article supprimé")


# @articles_router.get("/{article_id}")
# def get_multiple_articles(ids: List[int], db=Depends(get_db)):
#     if not ids:
#         raise HTTPException(status_code=400)
#     placeholders = ','.join(['%s'] * len(ids))
#     query = f"SELECT * FROM articles WHERE id IN ({placeholders})"
#     db.execute(query, tuple(ids))
#     result = db.fetchall()
#     if not result:
#         raise HTTPException(status_code=404)
#     return result


# class IdList(BaseModel):
#     ids: list[int]
    
# @articles_router.post("/by_ids")
# def get_articles_by_ids(data: IdList, db=Depends(get_db)):
#     if not data.ids:
#         raise HTTPException(status_code=400)
#     placeholders = ','.join(['%s'] * len(data.ids))
#     query = f"SELECT * FROM articles WHERE id IN ({placeholders})"
#     db.execute(query, tuple(data.ids))
#     return db.fetchall()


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
    hashed_pw = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt())
    db.execute("UPDATE users SET password = %s WHERE id = %s", (hashed_pw, user_id))
    db.connection.commit()
    return 


app.include_router(articles_router)
app.include_router(users_router)

@app.get("/")
def root():
    return ("Bienvenue sur mon API MariaDB")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

