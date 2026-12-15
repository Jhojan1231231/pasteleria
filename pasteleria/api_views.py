from rest_framework import generics
from .models import Producto, Linea, Encargo
from .serializers import ProductoSerializer, LineaSerializer, EncargoSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated



class LineaListAPIView(generics.ListAPIView):
    permission_classes = [AllowAny]
    queryset = Linea.objects.all()
    serializer_class = LineaSerializer


class ProductoListAPIView(generics.ListAPIView):
    permission_classes = [AllowAny]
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
    permission_classes = [AllowAny]
    serializer_class = ProductoSerializer

    def get_queryset(self):
        return Producto.objects.filter(
            disponible=True
        ).select_related('linea')
        
    

class EncargoListCreateAPIView(generics.ListCreateAPIView):

    serializer_class = EncargoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Encargo.objects.filter(
            usuario=self.request.user
        ).select_related('producto')

    def perform_create(self, serializer):
        serializer.save()


class EncargoDetailAPIView(generics.RetrieveAPIView):

    serializer_class = EncargoSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Encargo.objects.filter(
            usuario=self.request.user
        ).select_related('producto')