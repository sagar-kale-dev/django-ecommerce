class AppException(Exception):
    status_code = 400
    default_message = "Bad request"
    error_code = "BAD_REQUEST"

    def __init__(self, message=None, *, error_code=None, status_code=None, details=None):
        self.message = message or self.default_message
        self.error_code = error_code or self.error_code
        if status_code is not None:
            self.status_code = status_code
        self.details = details
        super().__init__(self.message)


class NotFoundError(AppException):
    status_code = 404
    default_message = "Resource not found"
    error_code = "NOT_FOUND"


class UnauthorizedError(AppException):
    status_code = 401
    default_message = "Authentication credentials were not provided or are invalid"
    error_code = "UNAUTHORIZED"


class PermissionDeniedError(AppException):
    status_code = 403
    default_message = "You do not have permission to perform this action"
    error_code = "PERMISSION_DENIED"
