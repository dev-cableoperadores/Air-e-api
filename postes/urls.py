from django.urls import path
from . import views

urlpatterns = [
    # Ruta para listar todos los Postes y crear uno nuevo GET y POST
    path('', views.PostesListCreateView.as_view(), name='postes-list-create'),
    # Ruta para obtener, actualizar o eliminar un Poste específico por su ID GET, PUT, PATCH y DELETE
    path('<int:pk>', views.PostesDetailView.as_view(), name='postes-detail'),
    # Ruta para listar postes por cableoperador específico por su ID GET
    path('cableoperador/<int:cableoperador_id>/', views.PostesByCableoperadorView.as_view(), name='postes-by-cableoperador'),
]