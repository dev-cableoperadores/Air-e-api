from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import PushSubscription
from .push_serializers import PushSubscriptionSerializer


class PushSubscribeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        """Guardar subscription push del inspector."""
        serializer = PushSubscriptionSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'ok': True}, status=status.HTTP_201_CREATED)

    def delete(self, request):
        """Eliminar subscription push."""
        endpoint = request.data.get('endpoint')
        if not endpoint:
            return Response({'error': 'endpoint is required'}, status=status.HTTP_400_BAD_REQUEST)
        PushSubscription.objects.filter(user=request.user, endpoint=endpoint).delete()
        return Response({'ok': True}, status=status.HTTP_204_NO_CONTENT)
