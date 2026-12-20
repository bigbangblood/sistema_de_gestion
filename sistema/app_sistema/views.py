from django.shortcuts import render, redirect
from .models import Solicitud
from .forms import SolicitudForm


def listar_solicitudes(request):
    solicitudes = Solicitud.objects.all()

    return render(request, 'solicitudes.html', {
        'solicitudes': solicitudes
    })
def crear_solicitud(request):

    if request.method == 'POST':
        formulario = SolicitudForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('listar_solicitudes')

    else:
        formulario = SolicitudForm()

    return render(request, 'crear_solicitud.html', {
        'formulario': formulario
    })