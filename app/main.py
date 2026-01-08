from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError

from .routes import router
from .database import engine, Base

app = FastAPI(title="Weather Data Manager API")

Base.metadata.create_all(bind=engine)

# Global DB exception handler
@app.exception_handler(SQLAlchemyError)
async def db_exception_handler(request: Request, exc: SQLAlchemyError):
    return JSONResponse(
        status_code=500,
        content={"detail": "Database error occurred"}
    )

app.include_router(router)
