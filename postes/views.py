from django.shortcuts import render
from .models import Postes
from .serializers import PostesSerializer
from rest_framework import generics
# Create your views here.

class PostesListCreateView(generics.ListCreateAPIView):
    queryset = Postes.objects.all().order_by('-cantidad_elemento')
    serializer_class = PostesSerializer
    pagination_class = None
    
class PostesDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Postes.objects.all()
    serializer_class = PostesSerializer
    
# postes por cableoperador
class PostesByCableoperadorView(generics.ListAPIView):
    serializer_class = PostesSerializer
    pagination_class = None  # Desactivar paginación
    def get_queryset(self):
        cableoperador_id = self.kwargs['cableoperador_id']
        return Postes.objects.filter(cableoperador__id=cableoperador_id).order_by('-cantidad_elemento')