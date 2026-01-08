from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .database import SessionLocal
from .schemas import WeatherCreate, WeatherUpdate, WeatherResponse
from .weather_api import fetch_weather
from .crud import (
    create_weather,
    get_weather,
    update_weather,
    delete_weather
)

router = APIRouter()


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/weather", response_model=WeatherResponse, status_code=201)
def create_weather_data(request: WeatherCreate, db: Session = Depends(get_db)):
    try:
        weather_data = fetch_weather(request.city)
    except Exception:
        raise HTTPException(status_code=503, detail="External weather service unavailable")

    if not weather_data:
        raise HTTPException(status_code=404, detail="City not found")

    return create_weather(
        db,
        request.city,
        weather_data["temperature"],
        weather_data["description"]
    )



# 2️⃣ GET: Read weather by ID
@router.get(
    "/weather/{weather_id}",
    response_model=WeatherResponse
)
def read_weather_data(
    weather_id: int,
    db: Session = Depends(get_db)
):
    weather = get_weather(db, weather_id)

    if not weather:
        raise HTTPException(
            status_code=404,
            detail="Weather record not found"
        )

    return weather


# 3️⃣ PUT: Update weather
@router.put(
    "/weather/{weather_id}",
    response_model=WeatherResponse
)
def update_weather_data(
    weather_id: int,
    request: WeatherUpdate,
    db: Session = Depends(get_db)
):
    weather = update_weather(
        db,
        weather_id,
        request.temperature,
        request.description
    )

    if not weather:
        raise HTTPException(
            status_code=404,
            detail="Weather record not found"
        )

    return weather


# 4️⃣ DELETE: Delete weather
@router.delete(
    "/weather/{weather_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_weather_data(
    weather_id: int,
    db: Session = Depends(get_db)
):
    weather = delete_weather(db, weather_id)

    if not weather:
        raise HTTPException(
            status_code=404,
            detail="Weather record not found"
        )

    return None
