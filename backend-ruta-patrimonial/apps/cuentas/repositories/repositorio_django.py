from contextlib import contextmanager
from django.contrib.auth import get_user_model
from django.db import DatabaseError
from apps.cuentas.interfaces import RepositorioUsuarios
from apps.nucleo.excepciones import ErrorAplicacion


@contextmanager
def _traducir_errores_bd():
    try:
        yield
    except DatabaseError as exc:
        raise ErrorAplicacion(str(exc)) from exc


class RepositorioUsuariosDjango(RepositorioUsuarios):
    def __init__(self, modelo_usuario=None):
        self._modelo_usuario = modelo_usuario or get_user_model()

    def existe_username(self, username):
        with _traducir_errores_bd():
            return self._modelo_usuario.objects.filter(username__iexact=username).exists()

    def existe_email(self, email):
        with _traducir_errores_bd():
            return self._modelo_usuario.objects.filter(email__iexact=email).exists()

    def crear(self, username, email, password):
        with _traducir_errores_bd():
            return self._modelo_usuario.objects.create_user(
                username=username,
                email=email,
                password=password,
            )
