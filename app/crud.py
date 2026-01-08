from sqlalchemy.orm import Session
from .models import Weather

# CREATE
def create_weather(db: Session, city: str, temperature: int, description: str):
    weather = Weather(
        city=city,
        temperature=temperature,
        description=description
    )
    db.add(weather)
    db.commit()
    db.refresh(weather)
    return weather


# READ
def get_weather(db: Session, weather_id: int):
    return db.query(Weather).filter(Weather.id == weather_id).first()


# UPDATE
def update_weather(db: Session, weather_id: int, temperature: int, description: str):
    weather = db.query(Weather).filter(Weather.id == weather_id).first()
    if not weather:
        return None

    weather.temperature = temperature
    weather.description = description
    db.commit()
    db.refresh(weather)
    return weather


# DELETE
def delete_weather(db: Session, weather_id: int):
    weather = db.query(Weather).filter(Weather.id == weather_id).first()
    if not weather:
        return None

    db.delete(weather)
    db.commit()
    return weather
