from rest_framework import serializers
from .models import PushSubscription


class PushSubscriptionSerializer(serializers.Serializer):
    """Acepta el formato { endpoint, keys: { p256dh, auth } } del frontend."""
    endpoint = serializers.URLField(max_length=500)
    keys = serializers.DictField(child=serializers.CharField())

    def validate_keys(self, value):
        if 'p256dh' not in value or 'auth' not in value:
            raise serializers.ValidationError("keys must contain 'p256dh' and 'auth'")
        return value

    def create(self, validated_data):
        user = self.context['request'].user
        keys = validated_data['keys']
        sub, _ = PushSubscription.objects.update_or_create(
            endpoint=validated_data['endpoint'],
            defaults={
                'user': user,
                'p256dh': keys['p256dh'],
                'auth': keys['auth'],
            }
        )
        return sub
