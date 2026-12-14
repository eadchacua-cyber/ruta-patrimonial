from rest_framework import serializers
from apps.sitios.models import Sitio


class SitioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sitio
        fields = [
            "id",
            "nombre",
            "descripcion",
            "categoria",
            "latitud",
            "longitud",
            "foto",
            "creado_en",
            "actualizado_en",
        ]
        read_only_fields = ["id", "creado_en", "actualizado_en"]


class SitioFotoSerializer(serializers.Serializer):
    foto = serializers.ImageField()