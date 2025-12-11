from fastapi import APIRouter, Depends, HTTPException
from helper import get_db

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

