from fastapi import FastAPI

from app.core.database import Base,engine

from contextlib import asynccontextmanager

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     print("Application started")
#     Base.metadata.create_all(engine)
#     yield
#     print("Application shutdown")

    

# app = FastAPI(lifespan=lifespan)
app = FastAPI()

app = FastAPI()

@app.get("/")
def health_check():
    return {"details": "ok"}