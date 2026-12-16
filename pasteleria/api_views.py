from rest_framework import generics, status
from .models import Producto, Linea, Encargo
from .serializers import ProductoSerializer, LineaSerializer, EncargoSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated, BasePermission, SAFE_METHODS
from rest_framework.response import Response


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




class ProductoStaffPermission(BasePermission):

    def has_permission(self, request, view):

        if request.method in SAFE_METHODS:
            return True

        return (
            request.user.is_authenticated
            and request.user.is_staff
        )
        
        
class ProductoDetailAPIView(generics.RetrieveUpdateAPIView):

    serializer_class = ProductoSerializer
    permission_classes = [ProductoStaffPermission]

    http_method_names = ['get', 'patch', 'head', 'options']

    def get_queryset(self):

        if (
            self.request.user.is_authenticated
            and self.request.user.is_staff
        ):
            return Producto.objects.all().select_related('linea')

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
        


