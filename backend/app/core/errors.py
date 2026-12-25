"""Unified safe error envelope and global FastAPI exception handlers."""

import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

logger = logging.getLogger("globalpath.errors")


def _error_response(
    status_code: int,
    code: str,
    message: str,
    request_id: str | None = None,
    field_errors: dict[str, str] | None = None,
) -> JSONResponse:
    error_body: dict[str, object] = {
        "code": code,
        "message": message,
        "request_id": request_id,
    }
    if field_errors:
        error_body["field_errors"] = field_errors
    return JSONResponse(status_code=status_code, content={"error": error_body})


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
        request_id = getattr(request.state, "request_id", None)
        return _error_response(
            status_code=exc.status_code,
            code=f"HTTP_{exc.status_code}",
            message=str(exc.detail) if exc.detail else "Request failed.",
            request_id=request_id,
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        request_id = getattr(request.state, "request_id", None)
        field_errors: dict[str, str] = {}
        for err in exc.errors():
            loc = ".".join(str(part) for part in err.get("loc", []) if part != "body")
            field_errors[loc or "request"] = err.get("msg", "Invalid value.")
        return _error_response(
            status_code=422,
            code="VALIDATION_ERROR",
            message="Please review the highlighted fields and try again.",
            request_id=request_id,
            field_errors=field_errors,
        )

    @app.exception_handler(Exception)
    async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        request_id = getattr(request.state, "request_id", None)
        logger.error(
            "Unhandled server error",
            extra={"extra_fields": {"request_id": request_id, "error_type": type(exc).__name__}},
        )
        return _error_response(
            status_code=500,
            code="INTERNAL_ERROR",
            message="Something went wrong. Please try again.",
            request_id=request_id,
        )
