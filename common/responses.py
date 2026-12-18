from rest_framework import status
from rest_framework.response import Response


class APIResponse:
    """Standardized JSON response builder"""

    @staticmethod
    def success(
        data=None,
        message: str = "Success",
        status_code: int = status.HTTP_200_OK,
    ) -> Response:
        payload = {
            "success": True,
            "message": message,
            "data": data,
            "errors": None
        }
        return Response(payload, status=status_code)

    @staticmethod
    def created(
        data=None,
        message: str = "Created",
    ) -> Response:
        return APIResponse.success(
            data=data,
            message=message,
            status_code=status.HTTP_201_CREATED
        )

    @staticmethod
    def deleted(
        data=None,
        message: str = "Deleted",
    ) -> Response:
        return APIResponse.success(
            data=data,
            message=message,
            status_code=status.HTTP_204_NO_CONTENT
        )

    @staticmethod
    def error(
        message: str = "Something went wrong",
        errors=None,
        status_code: int = status.HTTP_400_BAD_REQUEST,
    ) -> Response:
        payload = {
            "success": False,
            "message": message,
            "data": None,
            "errors": errors
        }
        return Response(payload, status=status_code)
