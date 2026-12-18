from django.http import JsonResponse
from app.exceptions import AppException


class ExceptionHandlerMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_exception(self, request, exception):
        if isinstance(exception, AppException):
            if exception.error_code is None or exception.message is None:
                return JsonResponse(
                    {"error": "INTERNAL_SERVER_ERROR",
                        "message": "An unexpected error occurred"},
                    status=500,
                )
            payload = {
                "error": exception.error_code,
                "message": exception.message,
            }
            if exception.details is not None:
                payload["details"] = exception.details
            return JsonResponse(payload, status=exception.status_code)
        return None
