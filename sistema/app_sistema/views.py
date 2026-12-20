from django.shortcuts import render, redirect, get_object_or_404
from .models import Solicitud
from .forms import SolicitudForm


def listar_solicitudes(request):
    busqueda = request.GET.get('busqueda', '')
    estado = request.GET.get('estado', '')

    solicitudes = Solicitud.objects.all()

    if busqueda:
        solicitudes = solicitudes.filter(
            solicitante__icontains=busqueda
        )

    if estado:
        solicitudes = solicitudes.filter(estado=estado)

    return render(request, 'solicitudes.html', {
        'solicitudes': solicitudes,
        'busqueda': busqueda,
        'estado': estado,
        'estados': Solicitud.ESTADOS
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

def editar_solicitud(request, id):
    solicitud = get_object_or_404(Solicitud, id=id)

    if request.method == 'POST':
        formulario = SolicitudForm(request.POST, instance=solicitud)

        if formulario.is_valid():
            formulario.save()
            return redirect('listar_solicitudes')

    else:
        formulario = SolicitudForm(instance=solicitud)

    return render(request, 'editar_solicitud.html', {
        'formulario': formulario
    })

def eliminar_solicitud(request, id):
    solicitud = get_object_or_404(Solicitud, id=id)

    if request.method == 'POST':
        solicitud.delete()
        return redirect('listar_solicitudes')

    return render(request, 'eliminar_solicitud.html', {
        'solicitud': solicitud
    })