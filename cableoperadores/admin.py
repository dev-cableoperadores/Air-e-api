from django.contrib import admin
from .models import Cableoperadores
# Register your models here.
from django.contrib import admin
from .models import Cableoperadores, Notificacion

@admin.register(Cableoperadores)
class CableoperadoresAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre']
    search_fields = ['nombre']

@admin.register(Notificacion)
class NotificacionAdmin(admin.ModelAdmin):
    list_display = ['id', 'cableoperador', 'tipo_notificacion', 'fecha', 'get_total_archivos', 'created_at']
    list_filter = ['tipo_notificacion', 'fecha', 'cableoperador']
    search_fields = ['cableoperador__name']
    readonly_fields = ['created_at', 'updated_at']
    
    def get_total_archivos(self, obj):
        return obj.get_total_archivos()
    get_total_archivos.short_description = 'Total Archivos'