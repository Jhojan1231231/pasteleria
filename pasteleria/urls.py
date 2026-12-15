from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views
from . import views, api_views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('', views.catalogo, name='catalogo'),

    path('producto/<int:producto_id>/', views.detalle_producto, name='detalle_producto'),
    path('comprobante/<uuid:codigo>/', views.comprobante, name='comprobante'),
    path('mis-encargos/', views.mis_encargos, name='mis_encargos'),
    path('registro/', views.registro, name='registro'),

    path(
        'login/',
        LoginView.as_view(
            template_name='pasteleria/login.html',
            redirect_authenticated_user=True
        ),
        name='login'
    ),

    path(
        'logout/',
        LogoutView.as_view(next_page='catalogo'),
        name='logout'
    ),
    
    path('api/lineas/', api_views.LineaListAPIView.as_view(), name='api_lineas'),

    path('api/productos/', api_views.ProductoListAPIView.as_view(), name='api_productos'),

    path('api/productos/<int:pk>/', api_views.ProductoDetailAPIView.as_view(), name='api_producto_detalle'),
    
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    path('api/encargos/', api_views.EncargoListCreateAPIView.as_view(), name='api_encargos'),

    path('api/encargos/<int:pk>/', api_views.EncargoDetailAPIView.as_view(), name='api_encargo_detalle'),
]