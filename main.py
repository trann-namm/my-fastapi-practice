from fastapi import FastAPI
from src.api.main_router import router

app = FastAPI()
app.include_router(router)
