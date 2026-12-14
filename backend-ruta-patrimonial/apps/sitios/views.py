from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from rest_framework.parsers import FormParser, MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.sitios.repositories.repositorio_django import RepositorioSitiosDjango
from apps.sitios.serializers import SitioFotoSerializer, SitioSerializer
from apps.sitios.services.servicio_sitios import ServicioSitios


def _construir_servicio():
    return ServicioSitios(RepositorioSitiosDjango())


class SitioListaCrearView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(
        parameters=[
            OpenApiParameter("search", str, description="Texto a buscar en nombre o descripción."),
            OpenApiParameter("categoria", str, description="Filtra por categoría."),
        ],
        responses=SitioSerializer(many=True),
    )
    def get(self, request):
        # La app envía "search"; se mantiene "texto" por compatibilidad.
        texto = request.query_params.get("search") or request.query_params.get("texto")
        categoria = request.query_params.get("categoria")
        servicio = _construir_servicio()
        sitios = servicio.listar_sitios(request.user, texto=texto, categoria=categoria)
        # Paginación: responde {count, next, previous, results} con páginas de PAGE_SIZE (20).
        paginador = PageNumberPagination()
        pagina = paginador.paginate_queryset(sitios, request, view=self)
        serializer = SitioSerializer(pagina, many=True, context={"request": request})
        return paginador.get_paginated_response(serializer.data)

    @extend_schema(request=SitioSerializer, responses={201: SitioSerializer})
    def post(self, request):
        serializer = SitioSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        servicio = _construir_servicio()
        sitio = servicio.crear_sitio(request.user, serializer.validated_data)
        salida = SitioSerializer(sitio, context={"request": request})
        return Response(salida.data, status=status.HTTP_201_CREATED)


class SitioDetalleView(APIView):
    permission_classes = [IsAuthenticated]

    @extend_schema(responses=SitioSerializer)
    def get(self, request, sitio_id):
        servicio = _construir_servicio()
        sitio = servicio.obtener_sitio(request.user, sitio_id)
        serializer = SitioSerializer(sitio, context={"request": request})
        return Response(serializer.data)

    @extend_schema(request=SitioSerializer, responses=SitioSerializer)
    def patch(self, request, sitio_id):
        serializer = SitioSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        servicio = _construir_servicio()
        sitio = servicio.actualizar_sitio(
            request.user, sitio_id, serializer.validated_data
        )
        salida = SitioSerializer(sitio, context={"request": request})
        return Response(salida.data)

    @extend_schema(responses={204: None})
    def delete(self, request, sitio_id):
        servicio = _construir_servicio()
        servicio.eliminar_sitio(request.user, sitio_id)
        return Response(status=status.HTTP_204_NO_CONTENT)


class SitioFotoView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    @extend_schema(request=SitioFotoSerializer, responses=SitioSerializer)
    def post(self, request, sitio_id):
        serializer = SitioFotoSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        servicio = _construir_servicio()
        sitio = servicio.subir_foto(
            request.user, sitio_id, serializer.validated_data["foto"]
        )
        salida = SitioSerializer(sitio, context={"request": request})
        return Response(salida.data)