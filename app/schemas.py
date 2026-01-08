from pydantic import BaseModel, Field

class WeatherCreate(BaseModel):
    city: str = Field(..., example="London")

class WeatherUpdate(BaseModel):
    temperature: int = Field(..., example=25)
    description: str = Field(..., example="Sunny")

class WeatherResponse(BaseModel):
    id: int
    city: str
    temperature: int
    description: str

    class Config:
        orm_mode = True
