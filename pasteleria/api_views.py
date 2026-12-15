from rest_framework import generics
from .models import Producto, Linea
from .serializers import ProductoSerializer, LineaSerializer


class LineaListAPIView(generics.ListAPIView):
    queryset = Linea.objects.all()
    serializer_class = LineaSerializer


class ProductoListAPIView(generics.ListAPIView):
    serializer_class = ProductoSerializer

    def get_queryset(self):
        productos = Producto.objects.filter(
            disponible=True
        ).select_related('linea')

        # Filtro por línea
        linea = self.request.query_params.get('linea')

        if linea and linea.isdigit():
            productos = productos.filter(linea_id=int(linea))

        # Búsqueda por nombre
        buscar = self.request.query_params.get('buscar')

        if buscar:
            productos = productos.filter(nombre__icontains=buscar)

        return productos


class ProductoDetailAPIView(generics.RetrieveAPIView):
    serializer_class = ProductoSerializer

    def get_queryset(self):
        return Producto.objects.filter(
            disponible=True
        ).select_related('linea')