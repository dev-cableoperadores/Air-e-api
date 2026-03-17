from django.urls import path
from .push_views import PushSubscribeView

urlpatterns = [
    path('subscribe/', PushSubscribeView.as_view(), name='push-subscribe'),
]
