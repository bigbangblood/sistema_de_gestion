# Uso de inteligencia artificial durante el desarrollo

## Trabajo realizado antes de utilizar IA

Antes de comenzar a utilizar ChatGPT, preparé por mi cuenta el entorno de desarrollo, instalé las dependencias iniciales, creé el proyecto de Django `sistema` y la aplicación `app_sistema`, y configuré la conexión con SQL Server. También generé el archivo `requirements.txt`.

Los comandos que utilicé durante esta etapa fueron:

```powershell
# Desde la raíz del proyecto
py -m venv entorno_virtual
py -m pip install django
django-admin startproject sistema

# Desde la carpeta sistema, donde está manage.py
py manage.py startapp app_sistema
pip install mssql-django
pip freeze > ..\requirements.txt
```

La explicación de estos comandos y los pasos de instalación para el evaluador se encuentran en el [README.md](README.md).

Cuando comencé a consultar la IA, el proyecto, la aplicación y el entorno virtual ya existían. La asistencia posterior se centró en los modelos, las vistas, los formularios, las plantillas, la solución de errores y la preparación de la entrega.

## Herramienta utilizada

ChatGPT a través de Codex, como asistente para entender los requisitos de la prueba técnica, planificar el desarrollo, aprender conceptos de Django, revisar el código y corregir errores. También se utilizó para implementar los estilos y preparar la configuración reutilizable de la base de datos.

Durante las primeras etapas seguí las instrucciones y escribí el código por mi cuenta, consultando dudas y probando cada funcionalidad. Posteriormente solicité que la IA implementara directamente los estilos, la configuración portable, la documentación y las mejoras de seguimiento, paginación y experiencia de usuario. Participé en las decisiones de diseño, propuse las nuevas funcionalidades y realicé pruebas manuales de los cambios.

## Actividades y ejemplos de prompts

Los siguientes son ejemplos de las preguntas y solicitudes relevantes realizadas durante el desarrollo, organizadas por etapa. Incluyen preguntas de aprendizaje, decisiones propias, errores y peticiones de implementación.

### Preparación, arquitectura y CRUD

| Pregunta o solicitud realizada | Resultado de la asistencia |
| --- | --- |
| «Estoy usando Django, Python y SQL Server. Vamos paso a paso. Necesito primero crear las vistas o que me des una guía de lo que vamos a hacer». | Se definió una ruta de desarrollo tomando como punto de partida el proyecto existente. |
| «¿Tienes control de lo que llevo en mi Visual? Ya instalé dependencias, creé el proyecto y la app». | Se revisó la estructura local y se identificó lo que ya había preparado. |
| «¿Primero se crean los modelos? ¿No eran las vistas?» | Se explicó la arquitectura Model-View-Template (MVT), las rutas y la razón de implementar primero el modelo. |
| «Nombre de objeto 'app_sistema_solicitud' no válido». | Se revisaron las migraciones y el nombre de la base de datos configurada. |
| «La base que creé se llama sistema_de_gestion_BD». | Se corrigió la configuración de SQL Server y se aplicaron las migraciones a la base correcta. |
| `ModuleNotFoundError: No module named 'app_sistema_de_gestion_BD'` | Se identificó la diferencia entre el nombre de la aplicación Django y el nombre de la base de datos. |
| «No me aparece el botón que dices» y «¿esto dónde va?». | Se revisaron las plantillas y se explicó dónde colocar los enlaces de registro y edición dentro de la tabla. |
| «¿Cómo entro al listado?» y «No me aparece la opción editar». | Se comprobó la ruta principal y el comportamiento de las acciones dentro de cada fila. |
| «Salió un error», «revisa» y «modifícalo tú». | Se diagnosticaron errores en los enlaces de eliminación, las condiciones de Django Templates y el filtro por estado. |
| «¿Estamos utilizando Django para el tema de front y back?» | Se explicaron las responsabilidades del frontend, backend, ORM y base de datos. |
| «Lo de los estilos te lo dejo a ti, hazlos como a ti te parezca, un diseño empresarial no muy elaborado que cumpla». | La IA implementó la plantilla base, los estilos y la presentación adaptable de los formularios y la tabla. |
| «¿Registrar categoría qué sería?» | Se explicó la clasificación de solicitudes internas y se aprobó sustituir el campo libre por categorías predefinidas. |

### Documentación, portabilidad y GitHub

| Pregunta o solicitud realizada | Resultado de la asistencia |
| --- | --- |
| «¿Cómo me sugieres que le ponga al commit?» | Se propusieron mensajes de commit que describieran el avance. Realicé los commits durante el desarrollo. |
| «Si es presencial y tienen un computador allá, las credenciales son diferentes». | Se planteó una configuración de SQL Server independiente de cada equipo. |
| «¿Digito mi contraseña dentro de las comillas?» | Se explicó el uso de `Read-Host -MaskInput` en PowerShell y las variables de entorno. |
| «Hazme todo ese proceso». | La IA trasladó la configuración a un archivo local excluido de Git, admitió variables de entorno y documentó los pasos para otro equipo. |
| «Revisa si cumplimos con todos los requisitos que pidieron». | Se contrastaron las funcionalidades, documentación y entrega con el enunciado de la prueba técnica. |
| «Antes de empezar a usar la IA creé e instalé algunos archivos [...] ¿Esto sí quedó documentado todo?» | Se registraron los trabajos iniciales realizados de manera autónoma y se incluyeron los comandos empleados. |
| «Deberías explicar para qué sirve cada uno de los comandos» y «La explicación de los comandos debe ir en el README». | Se documentó el propósito del entorno virtual, Django, la creación del proyecto y de la app, el backend SQL Server y `requirements.txt`. |
| «Si yo quiero correr el proyecto en otra PC, ¿qué paso debo hacer?» | Se revisó y completó la guía de instalación, conexión, migraciones y ejecución local. |
| «¿En el documento de IA sí es bueno poner que me ayudaste mucho?» | Se aclaró la importancia de describir con transparencia la asistencia recibida y comprender el código desarrollado. |
| «Listo, ahora vamos a hacer el commit» y «Ya hice el push». | Se revisó el estado de los archivos y se comprobó la sincronización de la entrega inicial con GitHub. También se verificó la invitación al evaluador mediante la captura compartida. |

### Seguimiento, ANS y mejoras posteriores

| Pregunta o solicitud realizada | Resultado de la asistencia |
| --- | --- |
| «En una solicitud siempre hay una fecha estimada del caso, una fecha estimada de la solución y una fecha de cierre. Esto sirve para medir los ANS en un reporte». | Propuse los tres nuevos campos para facilitar el seguimiento y la medición de los plazos. La IA ayudó a definir su comportamiento. |
| «Con tres campos es más que suficiente para iniciar, ¿cómo planteas el flujo?» | Se definieron las fechas estimadas manuales, el cierre automático y los indicadores del ANS de solución. |
| «¿Cómo quedaría el formulario donde se registra la solicitud?» | Se planteó un formulario con una sección de fechas y el estado inicial Pendiente. |
| «¿Los estados que muestran cuáles serían?» y «¿Por qué dices que se puede mantener el estado finalizado?» | Se mantuvieron los tres estados solicitados en la prueba técnica y se definió el vínculo entre Finalizada y la fecha efectiva de cierre. |
| «¿Cómo propones que se avancen los casos, teniendo en cuenta que solo tenemos Editar y Eliminar?» | Se diseñaron las acciones Iniciar, Finalizar y Reabrir. |
| «Antes de eso muéstrame un flujo visual de cómo van a ser los cambios». | La IA preparó una vista previa interactiva del formulario, las transiciones y el indicador de ANS para revisar el diseño antes de implementarlo. |
| «Muéstrame paso a paso qué estás modificando para yo entender todo». | Se implementaron por etapas el modelo y la migración, los formularios y validaciones, las vistas y rutas de seguimiento, con explicación del código. |
| «Intenta conectarte de nuevo». | Se comprobó la conexión real con SQL Server y se aplicó la migración de las tres fechas, conservando las solicitudes existentes. |
| «¿Por qué validas dos veces la fecha_solucion?» | Se explicó que la primera comprobación verifica la existencia del valor y la segunda lo compara con la fecha de atención. Probé el formulario y confirmé que funcionaba. |
| «Funciona todo, necesito agregarle una paginación que muestre máximo 5 registros». | Se implementó `Paginator` de Django, con orden estable y conservación de los filtros entre páginas. |
| «Organiza la página en una parte donde se vea bien», «esta otra parte no está muy estética» y «organiza el padding y el margin». | Se reorganizaron la paginación, la presentación de los plazos y el espaciado de los formularios. |
| «En el README necesito actualices la guía de lo que hemos hecho hoy y agregues el paso a paso de cómo crear el superuser de admin de Django». | Se documentaron la migración, las reglas de seguimiento, el ANS, los comandos de ejecución y la creación del superusuario. |
| «Haz pruebas exhaustivas de experiencia de usuario en toda la aplicación; si encuentras fallos me dices y haces los ajustes». | Se revisaron las operaciones de la aplicación, los formularios y el diseño en varios tamaños de pantalla. Se corrigieron problemas de retorno al listado, validación, mensajes y acciones visibles. |
| «Cuando le doy clic a reabrir y estoy desde muy abajo, se desplaza con el scroll hacia arriba [...] crea un pop-up flotante». | Detecté durante mis pruebas un salto de posición al cambiar el estado. La IA incorporó actualizaciones del seguimiento desde la misma página y notificaciones flotantes para conservar la posición de lectura. |
| «Ese pop-up se puede desaparecer automáticamente después de un tiempo determinado. Aplica el tiempo según la experiencia de UX». | Se configuraron cinco segundos para las confirmaciones y nueve para las advertencias y errores, con pausa al pasar el cursor o enfocar la notificación. |

## Resultados que tuvieron que corregirse

- La configuración apuntaba inicialmente a una base llamada `libreria`. Se identificó que la base prevista por el proyecto era `sistema_de_gestion_BD` y se volvieron a aplicar las migraciones en esa base.
- Durante la configuración de la base se modificó accidentalmente el nombre de la aplicación en `INSTALLED_APPS`. Se restauró el nombre `app_sistema`.
- El enlace de nueva solicitud se colocó inicialmente en la plantilla del formulario. Se trasladó al listado para permitir el acceso desde la página principal.
- En la tabla, los enlaces de edición y eliminación se colocaron fuera del ciclo de solicitudes. Se corrigió su ubicación para que cada enlace recibiera el identificador correspondiente.
- En la condición del filtro de estados faltaban espacios alrededor de `==`, lo que produjo un error de sintaxis de Django Templates. Se corrigió la condición y se eliminaron etiquetas HTML duplicadas.
- El servidor de desarrollo necesitó recargar su configuración para reconocer la nueva carpeta de archivos estáticos. Se comprobó que la hoja de estilos se cargara después de la recarga.
- La conexión de prueba con SQL Server agotó inicialmente el tiempo de espera desde el entorno restringido. La conexión se verificó posteriormente y la migración de fechas se aplicó con éxito.
- Las fechas nuevas necesitaban manejar la misma zona horaria del equipo. Se configuró `DJANGO_TIME_ZONE` con el valor predeterminado `America/Bogota` y se comprobó la conversión correcta de las horas de registro, atención, solución y cierre.
- La paginación inicialmente se encontraba al pie de la tabla. Se trasladó a una posición visible y se mantuvo también una navegación inferior para facilitar el uso del listado.
- En pantallas intermedias, la tabla podía requerir desplazamiento horizontal y ocultar las acciones. Se implementó una presentación en tarjetas para pantallas estrechas y se ajustaron los márgenes, el tamaño y la alineación de los campos.
- Al cancelar una edición se perdían la página y los filtros seleccionados. Se conservaron los parámetros de búsqueda y paginación en los enlaces, las operaciones de seguimiento y los retornos al listado.
- Las operaciones de creación, edición y eliminación carecían de una confirmación visible. Se añadieron mensajes, se incluyó información identificativa en la confirmación de eliminación y se mejoró el estado de búsqueda sin resultados.
- La validación entre las fechas se mostraba al enviar el formulario. Se agregó una comprobación inmediata en el navegador, conservando la validación del lado de Django.
- Detecté que cambiar el estado de una solicitud recargaba el listado y desplazaba el scroll hasta arriba. Se añadió una actualización del listado mediante JavaScript y notificaciones flotantes para verificar el cambio desde el mismo punto. Los avisos se cierran automáticamente después de un tiempo determinado, y también pueden cerrarse manualmente.

## Cómo se validaron las respuestas

- El desarrollo se dividió en etapas y se probaron las funciones en el navegador antes de continuar.
- Se verificó la creación de las tablas y la conexión con SQL Server mediante migraciones y consultas.
- Se probaron manualmente el registro, la edición, la eliminación, la búsqueda, el filtro y los campos obligatorios.
- Se ejecutó `python manage.py check` y se comprobó el renderizado de las plantillas con Django.
- Se inspeccionó el diseño en el navegador, incluyendo la presentación en una pantalla estrecha.
- Se probó la paginación con ocho solicitudes temporales, comprobando que la primera página contuviera cinco y la segunda tres, con los filtros conservados.
- Se realizaron pruebas de integración de los formularios, las transiciones de estado, la fecha real de cierre y los resultados de ANS directamente en SQL Server. Se utilizaron transacciones revertidas al finalizar las pruebas automatizadas.
- También se revisó el flujo desde el navegador con registros temporales: se probaron datos obligatorios, fechas invertidas, creación, edición, inicio, finalización, reapertura, ANS vigente, vencido, cumplido e incumplido y cancelación o confirmación de la eliminación. Los casos temporales del navegador fueron eliminados al terminar esas pruebas.
- Se comprobó la visualización en anchos de pantalla de 1280, 835, 390 y 320 píxeles, verificando el acceso a los controles y el ajuste de la tabla y los formularios.
- Se verificó la ruta del panel de administración de Django y se documentaron los pasos de creación del superusuario en el README.
- Se volvió a probar Iniciar, Finalizar y Reabrir desde una pantalla móvil con desplazamiento vertical. Se comprobó que al reabrir una solicitud se mantuviera el scroll en 585 píxeles, se eliminara la fecha de cierre y se visualizara la notificación. Se verificó la desaparición automática del mensaje de éxito en aproximadamente cinco segundos y posteriormente se eliminó el caso temporal.

## Decisiones de implementación

Se utilizó un modelo `Solicitud`, junto con vistas basadas en funciones y un `ModelForm` compartido para crear y editar registros. El ORM de Django permite consultar SQL Server. Las plantillas reutilizan una estructura HTML común y una hoja de estilos. La configuración de conexión admite variables de entorno y un archivo local excluido del repositorio para facilitar la ejecución en otros equipos.

## Mejora posterior de seguimiento y ANS

Propuse incorporar las fechas estimadas de atención y solución, además de una fecha real de cierre, para medir los acuerdos de nivel de servicio (ANS). Con ayuda de la IA se diseñó una vista previa del flujo, se generó la migración y se añadieron las fechas al formulario con sus validaciones. También se implementaron las acciones Iniciar, Finalizar y Reabrir, la generación automática de la fecha de cierre y el indicador de cumplimiento del plazo de solución.

Probé los formularios desde el navegador y validé el funcionamiento antes de continuar al flujo de estados. La IA comprobó la migración y realizó pruebas de las operaciones en SQL Server mediante transacciones revertidas al finalizar, incluyendo transiciones inválidas, reapertura y resultados de ANS cumplidos e incumplidos.
