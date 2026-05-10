from django.db import models

class Equipo(models.Model):
    # Usamos serviceTag como llave primaria porque es única por hardware
    service_tag = models.CharField(max_length=100, primary_key=True, verbose_name="Service Tag")
    perfil_ad = models.CharField(max_length=100, verbose_name="Nombre en AD / Hostname")
    usuario_sesion = models.CharField(max_length=100, verbose_name="Último Usuario")
    ip_address = models.GenericIPAddressField(verbose_name="Dirección IP")
    marca = models.CharField(max_length=100)
    modelo = models.CharField(max_length=100)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Equipo"
        verbose_name_plural = "Equipos"
        ordering = ['-fecha_actualizacion']

    def __str__(self):
        return f"{self.perfil_ad} ({self.service_tag})"

class Monitor(models.Model):
    # Relación: Una PC puede tener varios monitores
    equipo = models.ForeignKey(Equipo, on_delete=models.CASCADE, related_name='monitores')
    marca = models.CharField(max_length=100, blank=True, null=True)
    modelo = models.CharField(max_length=100, blank=True, null=True)
    serie = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"Monitor {self.marca} - {self.equipo.perfil_ad}"