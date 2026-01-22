from fastapi import FastAPI
from api.routers import user_router


app = FastAPI()

app.include_router(user_router.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
