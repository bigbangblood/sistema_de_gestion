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

## Actividades y ejemplos de prompts

| Actividad | Ejemplo de solicitud realizada a la IA |
| --- | --- |
| Planificación | «Estoy usando Django, Python y SQL Server. Vamos paso a paso. Necesito primero crear las vistas o que me des una guía de lo que vamos a hacer». |
| Comprensión de la arquitectura | «¿Primero se crean los modelos? ¿No eran las vistas?» |
| Diagnóstico de errores | «Nombre de objeto 'app_sistema_solicitud' no válido». |
| Depuración de la interfaz | «No me aparece la opción editar». |
| Diseño | «Lo de los estilos te lo dejo a ti, hazlos como a ti te parezca, un diseño empresarial no muy elaborado que cumpla». |
| Portabilidad | «Si es presencial y tienen un computador allá, las credenciales son diferentes». |

## Resultados que tuvieron que corregirse

- La configuración apuntaba inicialmente a una base llamada `libreria`. Se identificó que la base prevista por el proyecto era `sistema_de_gestion_BD` y se volvieron a aplicar las migraciones en esa base.
- Durante la configuración de la base se modificó accidentalmente el nombre de la aplicación en `INSTALLED_APPS`. Se restauró el nombre `app_sistema`.
- El enlace de nueva solicitud se colocó inicialmente en la plantilla del formulario. Se trasladó al listado para permitir el acceso desde la página principal.
- En la tabla, los enlaces de edición y eliminación se colocaron fuera del ciclo de solicitudes. Se corrigió su ubicación para que cada enlace recibiera el identificador correspondiente.
- En la condición del filtro de estados faltaban espacios alrededor de `==`, lo que produjo un error de sintaxis de Django Templates. Se corrigió la condición y se eliminaron etiquetas HTML duplicadas.
- El servidor de desarrollo necesitó recargar su configuración para reconocer la nueva carpeta de archivos estáticos. Se comprobó que la hoja de estilos se cargara después de la recarga.

## Cómo se validaron las respuestas

- El desarrollo se dividió en etapas y se probaron las funciones en el navegador antes de continuar.
- Se verificó la creación de las tablas y la conexión con SQL Server mediante migraciones y consultas.
- Se probaron manualmente el registro, la edición, la eliminación, la búsqueda, el filtro y los campos obligatorios.
- Se ejecutó `python manage.py check` y se comprobó el renderizado de las plantillas con Django.
- Se inspeccionó el diseño en el navegador, incluyendo la presentación en una pantalla estrecha.

## Decisiones de implementación

Se utilizó un modelo `Solicitud`, junto con vistas basadas en funciones y un `ModelForm` compartido para crear y editar registros. El ORM de Django permite consultar SQL Server. Las plantillas reutilizan una estructura HTML común y una hoja de estilos. La configuración de conexión admite variables de entorno y un archivo local excluido del repositorio para facilitar la ejecución en otros equipos.
