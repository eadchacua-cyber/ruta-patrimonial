class ErrorAplicacion(Exception):
    codigo_http = 400
    mensaje = "Error en la solicitud."

    def __init__(self, mensaje=None):
        super().__init__(mensaje or self.mensaje)


class NoEncontrado(ErrorAplicacion):
    codigo_http = 404
    mensaje = "Recurso no encontrado."


class Conflicto(ErrorAplicacion):
    codigo_http = 409
    mensaje = "Existe un conflicto con el recurso."
    