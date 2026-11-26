from fastapi import FastAPI

from app.routes import chat, geocode, health, layers, now, photos

app = FastAPI(title="Then & Now API", version="0.1.0")
for module in (health, photos, layers, geocode, now, chat):
    app.include_router(module.router)
