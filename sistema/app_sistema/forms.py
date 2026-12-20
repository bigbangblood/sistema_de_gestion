from django import forms
from .models import Solicitud


class SolicitudForm(forms.ModelForm):
    required_css_class = 'campo-obligatorio'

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

    fecha_estimada_atencion = forms.DateTimeField(
        label='Fecha estimada de atención',
        widget=forms.DateTimeInput(
            format='%Y-%m-%dT%H:%M',
            attrs={'type': 'datetime-local'},
        ),
        input_formats=['%Y-%m-%dT%H:%M'],
        error_messages={'required': 'Ingresa la fecha estimada de atención.'},
    )

    fecha_estimada_solucion = forms.DateTimeField(
        label='Fecha estimada de solución',
        widget=forms.DateTimeInput(
            format='%Y-%m-%dT%H:%M',
            attrs={'type': 'datetime-local'},
        ),
        input_formats=['%Y-%m-%dT%H:%M'],
        error_messages={'required': 'Ingresa la fecha estimada de solución.'},
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        categoria_actual = self.instance.categoria

        # Permite conservar las categorías de las solicitudes anteriores.
        if self.instance.pk and categoria_actual not in dict(self.CATEGORIAS):
            self.fields['categoria'].choices = self.CATEGORIAS + [
                (categoria_actual, categoria_actual),
            ]

    def clean(self):
        cleaned_data = super().clean()
        fecha_atencion = cleaned_data.get('fecha_estimada_atencion')
        fecha_solucion = cleaned_data.get('fecha_estimada_solucion')

        if fecha_atencion and fecha_solucion and fecha_solucion < fecha_atencion:
            self.add_error(
                'fecha_estimada_solucion',
                'La fecha de solución debe ser igual o posterior a la fecha de atención.',
            )

        return cleaned_data

    class Meta:
        model = Solicitud
        fields = [
            'solicitante', 'descripcion', 'categoria',
            'fecha_estimada_atencion', 'fecha_estimada_solucion',
        ]
        labels = {'descripcion': 'Descripción'}

        error_messages = {
            'solicitante': {
                'required': 'Ingresa el nombre del solicitante.',
            },
            'descripcion': {
                'required': 'Ingresa la descripción de la solicitud.',
            },
        }
