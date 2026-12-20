# Sistema de gestión de solicitudes internas

Aplicación web para centralizar las solicitudes internas de una organización, consultar su estado y facilitar su seguimiento.

## Funcionalidades

- Registrar, consultar, editar y eliminar solicitudes.
- Clasificar las solicitudes en categorías predefinidas.
- Buscar por nombre del solicitante y filtrar por estado.
- Navegar por el listado en páginas de hasta cinco solicitudes, conservando los filtros aplicados.
- Gestionar los estados Pendiente, En proceso y Finalizada mediante las acciones Iniciar, Finalizar y Reabrir.
- Asignar fechas estimadas de atención y solución, registrar automáticamente el cierre y consultar el cumplimiento del ANS de solución.
- Validar campos obligatorios y mostrar mensajes de error.
- Confirmar las operaciones mediante notificaciones flotantes y conservar la página y los filtros al regresar de una edición, eliminación o cambio de estado.
- Actualizar el estado de una solicitud desde el listado conservando la posición de desplazamiento.
- Conservar las solicitudes en SQL Server.
- Interfaz en español con diseño adaptable a diferentes tamaños de pantalla.

## Tecnologías

- Python 3.14.7 y Django 6.1.4.
- SQL Server, `mssql-django` y `pyodbc`.
- HTML, CSS y plantillas de Django.
- Git y GitHub para el control de versiones.

## Requisitos previos

- Python 3.14, con `pip` disponible.
- SQL Server instalado o acceso a una instancia de SQL Server.
- Microsoft ODBC Driver 17 for SQL Server (o Driver 18, configurado en el proyecto).
- Git, si se va a clonar el repositorio.

## Instalación local en Windows

### 1. Obtener el proyecto

```powershell
git clone https://github.com/bigbangblood/sistema_de_gestion.git
cd sistema_de_gestion
```

Si ya tienes el código, abre una terminal en la carpeta que contiene `requirements.txt`.

### 2. Crear el entorno virtual e instalar dependencias

```powershell
python -m venv entorno_virtual
.\entorno_virtual\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 3. Crear la base de datos

Conéctate a SQL Server mediante SQL Server Management Studio (SSMS) y crea una base de datos vacía con esta consulta, si todavía no existe:

```sql
CREATE DATABASE sistema_de_gestion_BD;
```

El usuario de SQL Server utilizado por la aplicación debe tener permisos para crear las tablas y operar sobre ellas en esta base de datos.

### 4. Configurar la conexión

Copia el archivo de ejemplo en la raíz del repositorio:

```powershell
Copy-Item settings.local.example.json settings.local.json
```

Abre `settings.local.json` con el editor y completa los datos de tu instancia:

| Campo | Descripción |
| --- | --- |
| `DB_NAME` | Nombre de la base de datos. |
| `DB_HOST` | Servidor, dirección o instancia de SQL Server. |
| `DB_PORT` | Puerto TCP del servidor; normalmente `1433`. |
| `DB_USER` | Usuario de autenticación de SQL Server. |
| `DB_PASSWORD` | Contraseña del usuario. |
| `DB_DRIVER` | Nombre exacto del controlador ODBC instalado. |
| `DJANGO_TIME_ZONE` | Zona horaria para mostrar y registrar las fechas de las solicitudes. El valor predeterminado es `America/Bogota` (UTC-5). |

Para una instancia con nombre, por ejemplo `SERVIDOR\SQLEXPRESS`, usa `SERVIDOR\\SQLEXPRESS` en el archivo JSON y deja el puerto vacío si la instancia usa descubrimiento dinámico. Si la instancia requiere un puerto TCP específico, indícalo.

El archivo `settings.local.json` está excluido de Git. Conserva tus credenciales únicamente en tu equipo.

También puedes configurar los mismos campos mediante variables de entorno de PowerShell, que tienen prioridad sobre el archivo local:

```powershell
$env:DB_NAME = "sistema_de_gestion_BD"
$env:DB_HOST = "localhost"
$env:DB_PORT = "1433"
$env:DB_USER = Read-Host "Usuario de SQL Server"
$env:DB_PASSWORD = Read-Host "Contraseña de SQL Server" -MaskInput
$env:DB_DRIVER = "ODBC Driver 17 for SQL Server"
$env:DJANGO_TIME_ZONE = "America/Bogota"
```

La aplicación genera una clave secreta de Django para uso local si no se proporciona `DJANGO_SECRET_KEY`. Puedes establecer una clave propia en esa variable o en `settings.local.json` para conservarla entre reinicios.

### 5. Aplicar migraciones y ejecutar

Desde la raíz del repositorio, entra en la carpeta del proyecto:

```powershell
cd sistema
python manage.py check
python manage.py migrate
python manage.py runserver
```

Abre [http://127.0.0.1:8000/](http://127.0.0.1:8000/) en el navegador. El servidor debe seguir ejecutándose en la terminal. Para detenerlo, presiona `Ctrl+C`.

### 6. Actualizar una instalación existente

Después de descargar una versión nueva del proyecto, activa el entorno virtual desde la carpeta raíz y aplica sus migraciones:

```powershell
.\entorno_virtual\Scripts\Activate.ps1
cd sistema
python manage.py check
python manage.py migrate
python manage.py runserver
```

La migración `0002_solicitud_fecha_cierre_and_more.py` agrega las tres columnas de fechas a la tabla `app_sistema_solicitud` y permite conservar las solicitudes anteriores. Los nuevos campos comienzan con valores vacíos en esos registros, por lo que sus plazos pueden asignarse posteriormente editando cada solicitud.

## Crear un superusuario de Django

El superusuario es una cuenta de la aplicación con permisos administrativos para acceder al panel de Django y gestionar sus usuarios y grupos. Sus credenciales son independientes de las utilizadas para conectarse a SQL Server.

1. Activa el entorno virtual desde la raíz del repositorio y entra a la carpeta que contiene `manage.py`.

   ```powershell
   .\entorno_virtual\Scripts\Activate.ps1
   cd sistema
   ```

2. Aplica las migraciones para garantizar que existan las tablas de autenticación de Django.

   ```powershell
   python manage.py migrate
   ```

3. Ejecuta el comando para crear el administrador.

   ```powershell
   python manage.py createsuperuser
   ```

4. Completa los datos que solicita la terminal:
   - **Nombre de usuario (Username):** identificador del administrador.
   - **Correo electrónico (Email address):** correo electrónico del administrador.
   - **Contraseña (Password):** contraseña.
   - **Confirmación de contraseña (Password again):** repetir la contraseña.

   La contraseña se introduce de forma oculta. Si Django detecta una contraseña débil, selecciona una más segura. Al completar el proceso, se mostrará `Superuser created successfully.`

5. Inicia el servidor de desarrollo.

   ```powershell
   python manage.py runserver
   ```

6. Abre [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) e inicia sesión con el usuario y la contraseña creados. La gestión de solicitudes se realiza desde [la aplicación principal](http://127.0.0.1:8000/).

## Guía de seguimiento y ANS

### Datos y fechas de una solicitud

El formulario solicita el nombre del solicitante, la descripción, una categoría predefinida y las dos fechas estimadas. Todas las solicitudes nuevas comienzan en estado Pendiente.

| Campo | Comportamiento |
| --- | --- |
| Fecha de registro (`fecha`) | Django la asigna automáticamente al crear la solicitud. |
| Fecha estimada de atención (`fecha_estimada_atencion`) | Fecha y hora objetivo para atender el caso, seleccionada manualmente. |
| Fecha estimada de solución (`fecha_estimada_solucion`) | Fecha y hora límite para resolverlo, seleccionada manualmente. |
| Fecha de cierre (`fecha_cierre`) | Se registra automáticamente al finalizar y se limpia al reabrir. |

Las fechas estimadas son obligatorias al registrar o editar una solicitud. La fecha estimada de solución debe ser igual o posterior a la fecha estimada de atención. Todos los horarios utilizan la zona horaria configurada en `DJANGO_TIME_ZONE`.

### Avanzar una solicitud

Las acciones disponibles dependen del estado actual y se encuentran en el listado:

| Estado actual | Acción | Estado siguiente | Efecto sobre el cierre |
| --- | --- | --- | --- |
| Pendiente | Iniciar | En proceso | La solicitud permanece abierta. |
| En proceso | Finalizar | Finalizada | Se registra la fecha y hora de cierre. |
| Finalizada | Reabrir | En proceso | Se limpia la fecha de cierre. |

Los botones Editar y Eliminar permiten modificar la información y los plazos o borrar una solicitud mediante confirmación. La vista `cambiar_estado` valida la transición permitida y actualiza el estado y la fecha de cierre conjuntamente.

Las acciones Iniciar, Finalizar y Reabrir actualizan el listado mediante JavaScript y conservan la posición del scroll. Las confirmaciones se muestran en la esquina superior derecha durante cinco segundos. Las advertencias y los errores permanecen nueve segundos. El temporizador se pausa mientras se pasa el cursor o se mantiene el foco sobre la notificación, y las alertas también pueden cerrarse manualmente.

### Indicador de cumplimiento del ANS

El ANS (Acuerdo de Nivel de Servicio) de solución se calcula comparando la fecha estimada de solución con el momento actual, para solicitudes abiertas, o con la fecha real de cierre, para solicitudes finalizadas.

| Indicador | Condición |
| --- | --- |
| Vigente | Solicitud abierta dentro del plazo. |
| Vencido | Solicitud abierta después del plazo estimado. |
| Cumplido | Solicitud finalizada antes del plazo o exactamente en la fecha límite. |
| Incumplido | Solicitud finalizada después del plazo estimado. |
| Sin plazo | Solicitud sin fecha estimada de solución, como puede ocurrir con registros anteriores a la migración. |
| Sin fecha de cierre | Solicitud finalizada que tiene plazo de solución, pero carece de un cierre registrado. |

### Búsqueda y paginación

En el listado puedes buscar por nombre y filtrar por estado simultáneamente. Los espacios adicionales al inicio o al final del nombre se eliminan automáticamente. Los resultados se ordenan del más reciente al más antiguo y se muestran en páginas de cinco solicitudes como máximo. Los controles Anterior y Siguiente están disponibles encima y debajo del listado; la página y los filtros seleccionados se conservan al editar, eliminar o cambiar el estado de una solicitud. En pantallas estrechas, los datos se presentan como tarjetas con sus acciones visibles.

### Cambios técnicos implementados

| Archivo | Cambio |
| --- | --- |
| `models.py` | Campos de fechas y propiedad `resultado_ans` para calcular el cumplimiento. |
| `migrations/0002_solicitud_fecha_cierre_and_more.py` | Creación de las nuevas columnas en SQL Server. |
| `forms.py` | Selectores de fecha y hora, obligatoriedad de las fechas y validación de los plazos. |
| `views.py` | Transiciones de estado, cierre automático, edición de datos y paginación con `Paginator`. |
| `urls.py` | Ruta que recibe las acciones de seguimiento. |
| `templates/` y `static/css/estilos.css` | Formularios agrupados, presentación de las fechas, indicadores de ANS, mensajes de confirmación, diseño adaptable y controles de paginación. |
| `static/js/solicitudes.js` | Validación inmediata del orden de las fechas, actualización del seguimiento desde el listado y notificaciones flotantes temporizadas. |

## Comprobación de funcionamiento

1. Registra una solicitud de prueba con nombre, descripción, categoría y fechas estimadas. Comprueba que su estado inicial sea Pendiente.
2. Comprueba que aparezca en el listado y que permanezca después de recargar la página.
3. Edita la solicitud y modifica sus fechas estimadas.
4. Busca por nombre y combina la búsqueda con el filtro por estado.
5. Intenta registrar una solicitud incompleta y luego una solución estimada anterior a la atención. Verifica los mensajes de validación.
6. Presiona Iniciar y luego Finalizar. Verifica que se registre la fecha de cierre y aparezca el resultado del ANS. Al reabrirla, verifica que se limpie el cierre, se conserve el scroll y desaparezca el aviso automáticamente.
7. Registra al menos seis solicitudes de prueba. Navega entre páginas y verifica que cada página muestre hasta cinco registros. Repite la prueba aplicando filtros.
8. Edita una solicitud desde la segunda página o un listado filtrado y confirma que al guardar o cancelar se conserve la navegación.
9. Elimina una solicitud de prueba mediante la pantalla de confirmación, revisando el número de registro, categoría y descripción.
10. Comprueba el listado y los formularios en pantallas de distintos tamaños, incluyendo la visualización en tarjetas para dispositivos pequeños.

La aplicación es de ejecución local y no requiere servicios de Internet después de instalar sus dependencias.

## Estructura del proyecto

```text
sistema_de_gestion/
├── README.md
├── requirements.txt
├── settings.local.example.json
├── USO_IA.md
└── sistema/
    ├── manage.py
    ├── sistema/
    │   ├── settings.py
    │   └── urls.py
    └── app_sistema/
        ├── migrations/
        ├── static/css/estilos.css
        ├── static/js/solicitudes.js
        ├── templates/
        ├── models.py
        ├── forms.py
        ├── views.py
        └── urls.py
```

El modelo representa las solicitudes, las vistas ejecutan las operaciones y consultas, los formularios validan los datos y las plantillas HTML presentan la información.

## Comandos utilizados para crear el proyecto

Estos fueron los comandos utilizados durante la preparación inicial del entorno y la creación de la aplicación desde cero. Para ejecutar el proyecto existente, sigue las instrucciones de instalación local anteriores.

| Comando | Descripción |
| --- | --- |
| `py -m venv entorno_virtual` | Crea un entorno virtual de Python llamado `entorno_virtual`, que permite aislar las dependencias del proyecto de las instaladas en el resto del equipo. |
| `py -m pip install django` | Instala Django, el framework utilizado para desarrollar los modelos, las vistas, los formularios, las rutas y las plantillas de la aplicación. |
| `django-admin startproject sistema` | Genera la estructura inicial del proyecto Django, incluyendo `manage.py`, `settings.py` y las rutas principales. |
| `py manage.py startapp app_sistema` | Crea la aplicación encargada de gestionar las solicitudes internas dentro del proyecto Django. Se ejecuta desde la carpeta que contiene `manage.py`. |
| `pip install mssql-django` | Instala el backend de base de datos que permite a Django comunicarse con Microsoft SQL Server mediante el ORM. |
| `pip freeze > ..\requirements.txt` | Guarda el listado de paquetes instalados y sus versiones en `requirements.txt`, ubicado en la carpeta superior. Facilita la reproducción del entorno de desarrollo en otro equipo. |
| `python manage.py makemigrations app_sistema` | Genera archivos de migración a partir de los cambios en los modelos de la aplicación. |
| `python manage.py migrate` | Aplica las migraciones pendientes y actualiza las tablas de la base de datos. |
| `python manage.py check` | Ejecuta las comprobaciones de configuración y estructura de Django. |
| `python manage.py createsuperuser` | Crea una cuenta con permisos administrativos para el panel de Django. |
| `python manage.py runserver` | Inicia el servidor de desarrollo local. |

Antes de instalar los paquetes, activa el entorno virtual desde la raíz del proyecto con `.\entorno_virtual\Scripts\Activate.ps1`. El comando `pip freeze` indicado se ejecutó desde la carpeta `sistema`.

## Uso de inteligencia artificial

La asistencia de IA se utilizó durante la planificación, el aprendizaje y la depuración de la aplicación. Los detalles, ejemplos de prompts, correcciones y comprobaciones se encuentran en [USO_IA.md](USO_IA.md).
