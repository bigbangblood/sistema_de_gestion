const fechaAtencion = document.getElementById('id_fecha_estimada_atencion');
const fechaSolucion = document.getElementById('id_fecha_estimada_solucion');

if (fechaAtencion && fechaSolucion) {
    function actualizarPlazo() {
        if (fechaAtencion.value) {
            fechaSolucion.min = fechaAtencion.value;
        } else {
            fechaSolucion.removeAttribute('min');
        }

        const fechasInvertidas = fechaAtencion.value && fechaSolucion.value
            && fechaSolucion.value < fechaAtencion.value;

        fechaSolucion.setCustomValidity(fechasInvertidas
            ? 'La fecha de solución debe ser igual o posterior a la fecha de atención.'
            : '');
    }

    fechaAtencion.addEventListener('input', actualizarPlazo);
    fechaSolucion.addEventListener('input', actualizarPlazo);
    actualizarPlazo();
}

const campoInvalido = document.querySelector('.formulario [aria-invalid="true"]');
if (campoInvalido) {
    campoInvalido.focus();
}

const notificaciones = document.getElementById('notificaciones');

function temporizarNotificaciones() {
    notificaciones.querySelectorAll('.notificacion').forEach(notificacion => {
        const duracion = notificacion.classList.contains('notificacion-success') ? 5000 : 9000;
        let temporizador;

        function pausar() {
            window.clearTimeout(temporizador);
        }

        function iniciar() {
            pausar();
            if (!notificacion.matches(':hover') && !notificacion.contains(document.activeElement)) {
                temporizador = window.setTimeout(() => notificacion.remove(), duracion);
            }
        }

        notificacion.addEventListener('mouseenter', pausar);
        notificacion.addEventListener('mouseleave', iniciar);
        notificacion.addEventListener('focusin', pausar);
        notificacion.addEventListener('focusout', event => {
            if (!notificacion.contains(event.relatedTarget)) {
                window.setTimeout(iniciar, 0);
            }
        });
        iniciar();
    });
}

function mostrarErrorSeguimiento() {
    const notificacion = document.createElement('div');
    notificacion.className = 'notificacion notificacion-error';

    const mensaje = document.createElement('span');
    mensaje.textContent = 'No se pudo confirmar el cambio. Actualiza el listado para verificar el estado.';

    const cerrar = document.createElement('button');
    cerrar.type = 'button';
    cerrar.className = 'cerrar-notificacion';
    cerrar.setAttribute('aria-label', 'Cerrar notificación');
    cerrar.textContent = '×';

    notificacion.append(mensaje, cerrar);
    notificaciones.replaceChildren(notificacion);
    temporizarNotificaciones();
}

notificaciones.addEventListener('click', event => {
    const cerrar = event.target.closest('.cerrar-notificacion');
    if (cerrar) {
        cerrar.closest('.notificacion').remove();
    }
});
temporizarNotificaciones();

let actualizandoSeguimiento = false;

document.addEventListener('submit', async event => {
    const formulario = event.target;
    if (!formulario.matches('form[data-seguimiento]')) {
        return;
    }

    const panel = document.getElementById('panel-solicitudes');
    if (!panel) {
        return;
    }

    event.preventDefault();
    if (actualizandoSeguimiento) {
        return;
    }

    const fila = formulario.closest('tr');
    const teniaFoco = formulario.contains(document.activeElement);
    const datos = new FormData(formulario);
    const botones = panel.querySelectorAll('form[data-seguimiento] button');

    actualizandoSeguimiento = true;
    botones.forEach(boton => { boton.disabled = true; });
    panel.setAttribute('aria-busy', 'true');

    try {
        const respuesta = await fetch(formulario.action, {
            method: 'POST',
            body: datos,
            credentials: 'same-origin',
        });
        if (!respuesta.ok) {
            throw new Error('Respuesta inválida');
        }

        const documento = new DOMParser().parseFromString(await respuesta.text(), 'text/html');
        const nuevoPanel = documento.getElementById('panel-solicitudes');
        const nuevasNotificaciones = documento.getElementById('notificaciones');
        if (!nuevoPanel || !nuevasNotificaciones) {
            throw new Error('Listado no disponible');
        }

        // Conserva la posición visible del caso aunque cambie la altura de la tabla.
        const posicionFila = fila.getBoundingClientRect().top;
        const scrollAnterior = window.scrollY;
        const scrollHorizontal = window.scrollX;

        panel.replaceWith(nuevoPanel);
        notificaciones.replaceChildren(...nuevasNotificaciones.childNodes);
        temporizarNotificaciones();

        const nuevaFila = document.getElementById(fila.id);
        if (nuevaFila) {
            const diferencia = nuevaFila.getBoundingClientRect().top - posicionFila;
            window.scrollTo(scrollHorizontal, window.scrollY + diferencia);
        } else {
            window.scrollTo(scrollHorizontal, scrollAnterior);
        }

        if (teniaFoco) {
            const siguienteControl = nuevaFila?.querySelector('form[data-seguimiento] button')
                || nuevoPanel.querySelector('.titulo-listado h2');
            siguienteControl?.focus({ preventScroll: true });
        }
    } catch (error) {
        mostrarErrorSeguimiento();
    } finally {
        actualizandoSeguimiento = false;
        panel.removeAttribute('aria-busy');
        botones.forEach(boton => { boton.disabled = false; });
    }
});
