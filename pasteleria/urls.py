from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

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
]