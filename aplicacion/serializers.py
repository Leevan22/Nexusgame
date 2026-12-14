from rest_framework import serializers
from aplicacion.models import Plataforma, Videojuego, Solicitud


class PlataformaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plataforma
        fields = '__all__'


class VideojuegoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Videojuego
        fields = '__all__'

    def validate_valor_estimado(self, value):
        if value <= 0:
            raise serializers.ValidationError("El valor estimado debe ser mayor a 0.")
        return value


class SolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = Solicitud
        fields = '__all__'