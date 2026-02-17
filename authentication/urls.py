from django.urls import path
from .views import RegisterView, UserProfileView

urlpatterns = [
    # Ruta para obtener el perfil del usuario
    path('user/', UserProfileView.as_view(), name='user_profile'),
    # Ruta para registrar un nuevo usuario
    path('register/', RegisterView.as_view(), name='register'),
]