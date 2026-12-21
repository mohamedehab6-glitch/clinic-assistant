from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api.routes import router
from app.core.config import Settings
from app.core.errors import AppError
from app.providers.llm import LLMProvider
from app.repositories.clinic_info import ClinicInfoRepository
from app.services.answer import AnswerService


def error_response(status: int, code: str, message: str, details: list | None = None) -> JSONResponse:
    return JSONResponse({"error": {"code": code, "message": message, "details": details or []}}, status)


def create_app() -> FastAPI:
    settings = Settings()
    app = FastAPI(title="Clinic Booking Assistant", version="0.3.0")
    app.state.answers = AnswerService(LLMProvider(settings), ClinicInfoRepository(settings.CLINIC_INFO_PATH))
    app.include_router(router)

    @app.exception_handler(AppError)
    def app_error(request: Request, error: AppError):
        return error_response(error.status, error.code, error.message)

    @app.exception_handler(RequestValidationError)
    def invalid(request: Request, error: RequestValidationError):
        # Say which field is wrong, never its value (it may be a phone number)
        details = [{"field": str(e["loc"][-1]), "problem": e["msg"]} for e in error.errors()]
        return error_response(422, "validation_error", "Some fields are not valid.", details)

    return app


app = create_app()
