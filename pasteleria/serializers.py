from rest_framework import serializers
from .models import Producto, Linea



class LineaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Linea
        fields = ['id', 'nombre']


class ProductoSerializer(serializers.ModelSerializer):

    linea = serializers.StringRelatedField()
    agotado = serializers.SerializerMethodField()

    class Meta:
        model = Producto
        fields = [
            'id',
            'nombre',
            'descripcion',
            'imagen',
            'precio',
            'porciones',
            'apto_celiacos',
            'stock',
            'agotado',
            'disponible',
            'linea',
        ]

    def get_agotado(self, obj):
        return obj.stock == 0