from .models import *
from .serializers import *
from rest_framework import generics
from API.permissions import IsGroupMemberForWriteAndDelete

class InspectoresView(generics.ListCreateAPIView):
    queryset = Inspectores.objects.all()
    serializer_class = InspectoresSerializer
    permission_classes = [IsGroupMemberForWriteAndDelete]
class SingleInspectoresView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Inspectores.objects.all()
    serializer_class = InspectoresSerializer
    permission_classes = [IsGroupMemberForWriteAndDelete]