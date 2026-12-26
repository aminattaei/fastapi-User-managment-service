from fastapi import FastAPI

from app.api.v1.routes.users import router as users_router
app = FastAPI()

@app.get("/health_check")
def health_check():
    return {"details": "ok"}




app.include_router(users_router,prefix="/api/v1")
