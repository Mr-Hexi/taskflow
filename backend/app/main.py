from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.health import router as health_router
from app.api.router import api_router
from app.core.config import get_settings
from app.core.exceptions import AppError





def handle_app_error(_:Request, error:AppError)-> JSONResponse:
    return JSONResponse(status_code=error.status_code, content={"detail": str(error)})



def create_app()-> FastAPI:

    settings = get_settings()

    app = FastAPI(title=settings.app_name, debug=settings.debug)

    app.add_exception_handler(AppError, handle_app_error)
    app.include_router(health_router)
    app.include_router(api_router)
    return app


app = create_app()

