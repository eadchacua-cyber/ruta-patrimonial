from rest_framework.response import Response
from rest_framework.views import exception_handler

from apps.nucleo.excepciones import ErrorAplicacion


def manejar_errores(exc, context):
    if isinstance(exc, ErrorAplicacion):
        return Response(
            {"detalle": exc.mensaje},
            status=exc.codigo_http,
        )

    return exception_handler(exc, context)