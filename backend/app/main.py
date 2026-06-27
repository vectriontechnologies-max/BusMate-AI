from fastapi import FastAPI

from app.core.database import Base, engine

# Import all models so SQLAlchemy can register them
from app.models.user import User
from app.models.bus import Bus
from app.models.booking import Booking
from app.models.gps import GPSLocation
from app.models.route import Route

app = FastAPI(
    title="BusMate AI",
    description="AI-Powered Bus Travel Assistant",
    version="1.0.0"
)


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {
        "status": "success",
        "project": "BusMate AI",
        "message": "Backend Running Successfully"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }