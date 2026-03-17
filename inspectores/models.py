from django.db import models
from django.contrib.auth.models import User

# Modelo para representar a los inspectores
class Inspectores(models.Model):
    # Enlace UNO a UNO con el usuario de Django.
    # on_delete=models.CASCADE asegura que si el usuario se borra, también se borra el perfil.
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    
    # Campo para información adicional del técnico/inspector
    especialidad = models.CharField(max_length=100, blank=True)
    
    # Puedes añadir más campos relevantes aquí...
    
    def __str__(self):
        # Muestra el nombre completo del usuario en el Admin y formularios
        return self.user.get_full_name() or self.user.username
    

# Manejo de los archivos KMZ importados, con modelos para almacenar la información de las geometrías y sus puntos asociados.
class KMZImport(models.Model):
    """Registro de importación de archivo KMZ"""
    filename = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    features_count = models.IntegerField(default=0)
    
    def __str__(self):
        return f"{self.filename} - {self.uploaded_at}"

class GeoFeature(models.Model):
    """Modelo para almacenar geometrías del KMZ"""
    FEATURE_TYPES = [
        ('point', 'Punto'),
        ('linestring', 'Línea'),
        ('polygon', 'Polígono'),
        ('poste', 'Poste'),
    ]
    
    kmz_import = models.ForeignKey(KMZImport, on_delete=models.CASCADE, related_name='features')
    feature_type = models.CharField(max_length=20, choices=FEATURE_TYPES)
    name = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} ({self.feature_type})"

class GeoPoint(models.Model):
    """Coordenadas individuales (pueden ser parte de líneas o polígonos)"""
    feature = models.ForeignKey(GeoFeature, on_delete=models.CASCADE, related_name='points')
    latitude = models.FloatField()
    longitude = models.FloatField()
    altitude = models.FloatField(default=0)
    order = models.IntegerField(default=0)  # Para mantener el orden en líneas/polígonos
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"({self.latitude}, {self.longitude})"


class PushSubscription(models.Model):
    """Almacena las subscripciones push de los navegadores de los inspectores."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='push_subscriptions')
    endpoint = models.URLField(max_length=500, unique=True)
    p256dh = models.CharField(max_length=200)
    auth = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'PushSubscriptions'

    def __str__(self):
        return f"Push sub for {self.user.username} ({self.endpoint[:50]}...)"