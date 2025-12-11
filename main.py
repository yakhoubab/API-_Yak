from fastapi import FastAPI
import os 
import uvicorn
from routers.articles import articles_router
from routers.users import users_router

app = FastAPI(title="API MariaDB")
os_host=os.getenv("DB_HOST")
app.include_router(articles_router) 
app.include_router(users_router)

@app.get("/")  
def root():
    return ("Bienvenue sur mon API MariaDB")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

