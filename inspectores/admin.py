from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Inspectores)
admin.site.register(KMZImport)
admin.site.register(GeoFeature)
admin.site.register(GeoPoint)
admin.site.register(PushSubscription)