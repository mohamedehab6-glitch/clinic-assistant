class AppError(Exception):
    """An expected problem, explained in one safe sentence."""

    status = 400
    code = "app_error"

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class NotFoundError(AppError):
    status, code = 404, "not_found"


class ConflictError(AppError):
    status, code = 409, "conflict"


class UnavailableError(AppError):
    status, code = 503, "unavailable"
