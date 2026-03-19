from django.urls import path
from . import views

urlpatterns = [
    path('enviar/', views.enviar_ubicacion, name='enviar-ubicacion'),
    path('desactivar/', views.desactivar_ubicacion, name='desactivar-ubicacion'),
    path('activas/', views.ubicaciones_activas, name='ubicaciones-activas'),
]