from django.urls import path
from .views import transformar_excel

urlpatterns = [
    path("transformar/", transformar_excel, name="transformar_excel"),
]