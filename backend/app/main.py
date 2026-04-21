from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# from fastapi.exceptions import RequestValidationError
# from sqlalchemy.exc import SQLAlchemyError

from app.api.v1 import auth, bikes, rentals, repairs, locations, payments
from app.core.config import settings
from app.middleware import ProcessTimeMiddleware
from app.exceptions import (
    validation_exception_handler,
    sqlalchemy_exception_handler,
    general_exception_handler
)


app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url="/api/v1/openapi.json",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom middleware
app.add_middleware(ProcessTimeMiddleware)

# Exception handlers
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(SQLAlchemyError, sqlalchemy_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)

# Routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(bikes.router, prefix="/api/v1/bikes", tags=["Bikes"])
app.include_router(rentals.router, prefix="/api/v1/rentals", tags=["Rentals"])
app.include_router(repairs.router, prefix="/api/v1/repairs", tags=["Repairs"])
app.include_router(locations.router, prefix="/api/v1/locations", tags=["Locations"])
app.include_router(payments.router, prefix="/api/v1/payments", tags=["Payments"])


@app.get("/")
def root():
    return {
        "message": "Rental_Repair_Velo_Bike API is running",
        "version": settings.VERSION,
        "docs": "/api/docs"
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy"}
