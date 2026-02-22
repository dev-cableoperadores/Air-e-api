from . import views
from django.urls import path

urlpatterns = [
    path('', views.DashoardView.as_view(), name='resumen-dashboard'),
]