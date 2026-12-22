from fastapi import FastAPI

from core.database import Base,engine

from contextlib import asynccontextmanager

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     # Startup logic
#     yield
#     # Shutdown logic
    

app = FastAPI(lifespan=lifespan)

app = FastAPI()

@app.get("/")
def health_check():
    return {"details": "ok"}