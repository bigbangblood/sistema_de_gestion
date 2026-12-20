from django.db import models
from django.utils import timezone


class Solicitud(models.Model):

    ESTADOS = [
        ('pendiente', 'Pendiente'),
        ('en_proceso', 'En proceso'),
        ('finalizada', 'Finalizada'),
    ]

    solicitante = models.CharField(max_length=150)
    descripcion = models.TextField()
    categoria = models.CharField(max_length=100)
    fecha = models.DateTimeField(auto_now_add=True)
    fecha_estimada_atencion = models.DateTimeField(
        'fecha estimada de atención', null=True, blank=True
    )
    fecha_estimada_solucion = models.DateTimeField(
        'fecha estimada de solución', null=True, blank=True
    )
    fecha_cierre = models.DateTimeField(
        'fecha de cierre', null=True, blank=True, editable=False
    )
    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default='pendiente'
    )

    def __str__(self):
        return self.solicitante

    @property
    def resultado_ans(self):
        if self.fecha_estimada_solucion is None:
            return 'Sin plazo'

        if self.estado == 'finalizada':
            if self.fecha_cierre is None:
                return 'Sin fecha de cierre'
            if self.fecha_cierre <= self.fecha_estimada_solucion:
                return 'Cumplido'
            return 'Incumplido'

        if timezone.now() <= self.fecha_estimada_solucion:
            return 'Vigente'
        return 'Vencido'
