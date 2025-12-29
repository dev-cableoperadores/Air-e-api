from django.urls import path
from . import views

urlpatterns = [
    path('', views.PostesListCreateView.as_view(), name='postes-list-create'),
    path('<int:pk>', views.PostesDetailView.as_view(), name='postes-detail'),
    path('cableoperador/<int:cableoperador_id>/', views.PostesByCableoperadorView.as_view(), name='postes-by-cableoperador'),
]