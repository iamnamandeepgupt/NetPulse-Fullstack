from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import REPOSITORY_TYPE
from app.db.collections import ensure_indexes
from app.db.mongo import close_client, get_db
from app.repositories.device_repository import InMemoryDeviceRepository
from app.repositories.mongo_device_repository import MongoDeviceRepository
from app.routes import devices
from app.services.device_service import DeviceService

memory_repository = InMemoryDeviceRepository()


@asynccontextmanager
async def lifespan(app: FastAPI):
    if REPOSITORY_TYPE == "mongo":
        db = get_db()
        db.command("ping")
        ensure_indexes(db)
        repository = MongoDeviceRepository(db)
    else:
        repository = memory_repository
    devices.configure_service(DeviceService(repository))
    yield
    close_client()


app = FastAPI(title="NetPulse", version="1.1.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(devices.router)
