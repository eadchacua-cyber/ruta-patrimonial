from django.urls import path

from apps.sitios.views import (
    SitioDetalleView,
    SitioFotoView,
    SitioListaCrearView,
)

app_name = "sitios"

urlpatterns = [
    path("", SitioListaCrearView.as_view(), name="lista-crear"),
    path("<uuid:sitio_id>/", SitioDetalleView.as_view(), name="detalle"),
    path("<uuid:sitio_id>/foto/", SitioFotoView.as_view(), name="foto"),
]