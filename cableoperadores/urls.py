from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.CableoperadoresList.as_view(), name='cableoperadores-list'),
    path('detail/<int:pk>/', views.CableoperadoresDetail.as_view(), name='cableoperadores-detail'),
    path(
        '<int:cableoperador_pk>/notificaciones/', 
        views.NotificacionListByCableoperador.as_view(), 
        name='notificacion-by-cableoperador-list'
    ),
    path('notificaciones/', views.NotificacionListCreate.as_view(), name='notificacion-list-create'),
    path('notificaciones/<int:pk>/', views.NotificacionDetail.as_view(), name='notificacion-detail'),
    path('notificaciones/stats/', views.notificacion_stats, name='notificacion-stats'),
]
