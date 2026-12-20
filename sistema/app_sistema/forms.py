from django import forms
from .models import Solicitud


class SolicitudForm(forms.ModelForm):

    class Meta:
        model = Solicitud
        fields = ['solicitante', 'descripcion', 'categoria', 'estado']

        error_messages = {
            'solicitante': {
                'required': 'Ingresa el nombre del solicitante.',
            },
            'descripcion': {
                'required': 'Ingresa la descripción de la solicitud.',
            },
            'categoria': {
                'required': 'Ingresa una categoría.',
            },
            'estado': {
                'required': 'Selecciona un estado.',
            },
        }