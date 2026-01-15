from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Facturacion)
admin.site.register(registro_pago)

# buscador de facturas
class FacturacionAdmin(admin.ModelAdmin):
    search_fields = ['Num_factura', 'cableoperador__nombre', 'estado']
    