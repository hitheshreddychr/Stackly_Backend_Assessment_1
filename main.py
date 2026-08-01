# File: main.py - This file initializes the FastAPI application, configures middleware, handles global exceptions, and registers all application routes.


# import required libraries
from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

# import application logger
from core.logging_config import logger

# import API routers
from routes.auth import router as auth_router
from routes.users import router as users_router


# create FastAPI application
app = FastAPI(
    title="Stackly Backend Assessment",
    description="Backend Assessment Project",
    version="1.0.0"
)


# Log application startup
logger.info("Stackly Backend Assessment started successfully.")

# configure CORS Middleware - Allows frontend applications to communicate with the backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Global Exception Handler - Returns a consistent JSON response whenever an unexpected server error occurs.
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "message": "Internal Server Error",
            "error": str(exc)
        }
    )


# Home Endpoint - Displays the welcome message.
@app.get("/")
def home():
    return {
        "message": "Welcome to Stackly Backend Assessment"
    }

# Health Check Endpoint - Used to verify that the application is running.
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# Version Endpoint - Displays the current version of the backend application.
@app.get("/version")
def version():
    return {
        "version": "1.0.0"
    }

# Register Application Routers
app.include_router(auth_router)
app.include_router(users_router)