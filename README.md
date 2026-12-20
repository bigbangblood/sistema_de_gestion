# Sistema de gestión de solicitudes internas

Aplicación web para centralizar las solicitudes internas de una organización, consultar su estado y facilitar su seguimiento.

## Funcionalidades

- Registrar, consultar, editar y eliminar solicitudes.
- Clasificar las solicitudes en categorías predefinidas.
- Buscar por nombre del solicitante y filtrar por estado.
- Gestionar los estados Pendiente, En proceso y Finalizada.
- Validar campos obligatorios y mostrar mensajes de error.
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

## Comprobación de funcionamiento

1. Registra una solicitud de prueba con nombre, descripción, categoría y estado.
2. Comprueba que aparezca en el listado y que permanezca después de recargar la página.
3. Edita la solicitud y cambia su estado.
4. Busca por nombre y combina la búsqueda con el filtro por estado.
5. Intenta registrar una solicitud incompleta y verifica que se impida el guardado.
6. Elimina una solicitud de prueba mediante la pantalla de confirmación.

La fecha se asigna automáticamente al registrar cada solicitud. La aplicación es de ejecución local y no requiere servicios de Internet después de instalar sus dependencias.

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

Antes de instalar los paquetes, activa el entorno virtual desde la raíz del proyecto con `.\entorno_virtual\Scripts\Activate.ps1`. El comando `pip freeze` indicado se ejecutó desde la carpeta `sistema`.

## Uso de inteligencia artificial

La asistencia de IA se utilizó durante la planificación, el aprendizaje y la depuración de la aplicación. Los detalles, ejemplos de prompts, correcciones y comprobaciones se encuentran en [USO_IA.md](USO_IA.md).
