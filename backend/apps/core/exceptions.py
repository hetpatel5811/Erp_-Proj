from rest_framework.views import exception_handler
from rest_framework.response import Response
def api_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return Response({"code": "internal_error", "detail": "An unexpected error occurred."}, status=500)
    detail = response.data
    response.data = {"code": getattr(exc, "default_code", "validation_error"), "detail": detail, "request_id": context["request"].headers.get("X-Request-ID")}
    return response
