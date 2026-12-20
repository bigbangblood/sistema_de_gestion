from django import forms
from .models import Solicitud


class SolicitudForm(forms.ModelForm):
    CATEGORIAS = [
        ('', 'Selecciona una categoría'),
        ('Soporte técnico', 'Soporte técnico'),
        ('Recursos humanos', 'Recursos humanos'),
        ('Mantenimiento', 'Mantenimiento'),
        ('Administrativo', 'Administrativo'),
        ('Financiero', 'Financiero'),
        ('Otros', 'Otros'),
    ]

    categoria = forms.ChoiceField(
        label='Categoría',
        choices=CATEGORIAS,
        error_messages={
            'required': 'Selecciona una categoría.',
            'invalid_choice': 'Selecciona una categoría válida.',
        },
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        categoria_actual = self.instance.categoria

        # Permite conservar las categorías de las solicitudes anteriores.
        if self.instance.pk and categoria_actual not in dict(self.CATEGORIAS):
            self.fields['categoria'].choices = self.CATEGORIAS + [
                (categoria_actual, categoria_actual),
            ]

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
            'estado': {
                'required': 'Selecciona un estado.',
            },
        }
