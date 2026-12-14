from apps.sitios.excepciones import NombreDuplicado
from apps.sitios.interfaces.repositorio_sitios import RepositorioSitios


class ServicioSitios:
    def __init__(self, repositorio: RepositorioSitios):
        self.repositorio = repositorio

    def listar_sitios(self, propietario, texto=None, categoria=None):
        return self.repositorio.listar(propietario, texto=texto, categoria=categoria)

    def obtener_sitio(self, propietario, sitio_id):
        return self.repositorio.obtener_por_id(propietario, sitio_id)

    def crear_sitio(self, propietario, datos):
        nombre = datos.get("nombre", "").strip()
        if nombre and self.repositorio.existe_nombre(propietario, nombre):
            raise NombreDuplicado()
        return self.repositorio.crear(propietario, datos)

    def actualizar_sitio(self, propietario, sitio_id, datos):
        sitio = self.repositorio.obtener_por_id(propietario, sitio_id)
        if "nombre" in datos and datos["nombre"]:
            nombre = datos["nombre"].strip()
            if self.repositorio.existe_nombre(propietario, nombre, excluir_id=sitio.id):
                raise NombreDuplicado()
        return self.repositorio.actualizar(sitio, datos)

    def eliminar_sitio(self, propietario, sitio_id):
        sitio = self.repositorio.obtener_por_id(propietario, sitio_id)
        self.repositorio.eliminar(sitio)

    def subir_foto(self, propietario, sitio_id, archivo):
        sitio = self.repositorio.obtener_por_id(propietario, sitio_id)
        return self.repositorio.guardar_foto(sitio, archivo)
    