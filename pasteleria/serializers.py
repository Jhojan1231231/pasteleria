from rest_framework import serializers
from .models import Producto, Linea, Encargo
from datetime import date
from django.db import transaction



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


class EncargoSerializer(serializers.ModelSerializer):

    producto = serializers.PrimaryKeyRelatedField(
        queryset=Producto.objects.filter(disponible=True)
    )

    class Meta:
        model = Encargo
        fields = [
            'id',
            'producto',
            'fecha_retiro',
            'fecha_encargo',
            'cantidad',
            'codigo',
        ]

        read_only_fields = [
            'id',
            'fecha_encargo',
            'codigo',
        ]

    def validate(self, data):
        producto = data['producto']
        cantidad = data['cantidad']
        fecha_retiro = data['fecha_retiro']

        if fecha_retiro < date.today():
            raise serializers.ValidationError(
                'La fecha de retiro no puede estar en el pasado.'
            )

        if cantidad < 1 or cantidad > 3:
            raise serializers.ValidationError(
                'La cantidad debe estar entre 1 y 3.'
            )

        if cantidad > producto.stock:
            raise serializers.ValidationError(
                'No hay suficiente stock disponible.'
            )

        if not producto.disponible:
            raise serializers.ValidationError(
                'El producto no está disponible.'
            )

        return data

    def create(self, validated_data):
        request = self.context['request']

        with transaction.atomic():
            producto = Producto.objects.select_for_update().get(
                pk=validated_data['producto'].pk
            )

            cantidad = validated_data['cantidad']

            if not producto.disponible or cantidad > producto.stock:
                raise serializers.ValidationError(
                    'El producto ya no tiene stock suficiente.'
                )

            encargo = Encargo.objects.create(
                usuario=request.user,
                nombre_cliente=request.user.get_full_name() or request.user.username,
                correo=request.user.email,
                producto=producto,
                fecha_retiro=validated_data['fecha_retiro'],
                cantidad=cantidad,
            )

            producto.stock -= cantidad
            producto.save(update_fields=['stock'])

        return encargo