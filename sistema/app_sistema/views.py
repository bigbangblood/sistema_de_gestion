from django.contrib import messages
from django.core.paginator import Paginator
from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST
from .models import Solicitud
from .forms import SolicitudForm


def listar_solicitudes(request):
    busqueda = request.GET.get('busqueda', '').strip()
    estado = request.GET.get('estado', '')
    if estado not in dict(Solicitud.ESTADOS):
        estado = ''

    solicitudes = Solicitud.objects.all()

    if busqueda:
        solicitudes = solicitudes.filter(
            solicitante__icontains=busqueda
        )

    if estado:
        solicitudes = solicitudes.filter(estado=estado)

    solicitudes = solicitudes.order_by('-fecha', '-id')
    paginador = Paginator(solicitudes, 5)
    pagina = paginador.get_page(request.GET.get('pagina'))

    return render(request, 'solicitudes.html', {
        'pagina': pagina,
        'busqueda': busqueda,
        'estado': estado,
        'estados': Solicitud.ESTADOS
    })

def crear_solicitud(request):

    if request.method == 'POST':
        formulario = SolicitudForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            messages.success(request, 'Solicitud registrada correctamente.')
            return redirect('listar_solicitudes')

    else:
        formulario = SolicitudForm()

    return render(request, 'crear_solicitud.html', {
        'formulario': formulario,
        'url_listado': reverse('listar_solicitudes', query=request.GET),
    })

def editar_solicitud(request, id):
    solicitud = get_object_or_404(Solicitud, id=id)
    url_listado = reverse('listar_solicitudes', query=request.GET)

    if request.method == 'POST':
        formulario = SolicitudForm(request.POST, instance=solicitud)

        if formulario.is_valid():
            solicitud = formulario.save(commit=False)
            solicitud.save(update_fields=formulario.Meta.fields)
            messages.success(request, 'Los cambios se guardaron correctamente.')
            return redirect(url_listado)

    else:
        formulario = SolicitudForm(instance=solicitud)

    return render(request, 'editar_solicitud.html', {
        'formulario': formulario,
        'url_listado': url_listado,
    })

@require_POST
def cambiar_estado(request, id, accion):
    transiciones = {
        'iniciar': ('pendiente', 'en_proceso', 'La solicitud está en proceso.'),
        'finalizar': ('en_proceso', 'finalizada', 'Solicitud finalizada. Se registró la fecha de cierre.'),
        'reabrir': ('finalizada', 'en_proceso', 'Solicitud reabierta. Se limpió la fecha de cierre.'),
    }

    if accion not in transiciones:
        raise Http404('Acción de seguimiento no válida.')

    estado_anterior, estado_nuevo, mensaje = transiciones[accion]
    fecha_cierre = timezone.now() if estado_nuevo == 'finalizada' else None

    # Solo actualiza la solicitud si sigue en el estado esperado.
    actualizadas = Solicitud.objects.filter(id=id, estado=estado_anterior).update(
        estado=estado_nuevo,
        fecha_cierre=fecha_cierre,
    )

    if actualizadas:
        messages.success(request, mensaje)
    else:
        get_object_or_404(Solicitud, id=id)
        messages.warning(request, 'La solicitud cambió de estado. Revisa las acciones disponibles.')

    return redirect(reverse('listar_solicitudes', query=request.GET))


def eliminar_solicitud(request, id):
    solicitud = get_object_or_404(Solicitud, id=id)
    url_listado = reverse('listar_solicitudes', query=request.GET)

    if request.method == 'POST':
        solicitud.delete()
        messages.success(request, 'Solicitud eliminada correctamente.')
        return redirect(url_listado)

    return render(request, 'eliminar_solicitud.html', {
        'solicitud': solicitud,
        'url_listado': url_listado,
    })
