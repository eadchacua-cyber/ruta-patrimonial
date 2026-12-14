from django.db.models import Q
from apps.sitios.excepciones import SitioNoEncontrado
from apps.sitios.interfaces.repositorio_sitios import RepositorioSitios
from apps.sitios.models import Sitio


class RepositorioSitiosDjango(RepositorioSitios):
    def listar(self, propietario, texto=None, categoria=None):
        qs = Sitio.objects.filter(propietario=propietario)
        if texto:
            qs = qs.filter(
                Q(nombre__icontains=texto) | Q(descripcion__icontains=texto)
            )
        if categoria:
            qs = qs.filter(categoria=categoria)
        return qs

    def obtener_por_id(self, propietario, sitio_id):
        try:
            return Sitio.objects.get(id=sitio_id, propietario=propietario)
        except Sitio.DoesNotExist:
            raise SitioNoEncontrado()

    def existe_nombre(self, propietario, nombre, excluir_id=None):
        qs = Sitio.objects.filter(propietario=propietario, nombre__iexact=nombre)
        if excluir_id:
            qs = qs.exclude(id=excluir_id)
        return qs.exists()

    def crear(self, propietario, datos):
        return Sitio.objects.create(propietario=propietario, **datos)

    def actualizar(self, sitio, datos):
        for campo, valor in datos.items():
            setattr(sitio, campo, valor)
        sitio.save()
        return sitio

    def eliminar(self, sitio):
        sitio.delete()

    def guardar_foto(self, sitio, archivo):
        sitio.foto = archivo
        sitio.save(update_fields=["foto", "actualizado_en"])
        return sitio