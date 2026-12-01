# Cinebase — API de películas

Aplicación académica para administrar un catálogo de películas. Incluye una API REST creada con FastAPI, persistencia con SQLAlchemy y SQLite, autenticación JWT y una interfaz web sencilla para demostrar las operaciones CRUD.

## Tecnologías

- Python
- FastAPI y Uvicorn
- SQLAlchemy ORM
- SQLite
- PyJWT
- HTML, CSS y JavaScript

## Funcionalidades

- Iniciar sesión y generar un token JWT.
- Consultar el catálogo de películas.
- Consultar una película por su ID.
- Crear películas.
- Editar películas existentes.
- Eliminar películas.
- Buscar películas por título, descripción o categoría desde el frontend.
- Explorar y probar los endpoints en Swagger.

## Requisitos

- Python 3 instalado.
- Git (opcional, para clonar el repositorio).

## Instalación local

Clona el repositorio y entra en la carpeta del proyecto:

```bash
git clone <URL_DEL_REPOSITORIO>
cd FastApi
```

Crea y activa un entorno virtual.

En Windows PowerShell:

```powershell
python -m venv vnv
.\vnv\Scripts\Activate.ps1
```

Instala las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecutar la aplicación

Desde la carpeta principal del proyecto, inicia el servidor:

```bash
uvicorn main:app --reload
```

Abre estas direcciones en el navegador:

- Interfaz CRUD: <http://127.0.0.1:8000/>
- Documentación Swagger: <http://127.0.0.1:8000/docs>

La base de datos SQLite y la tabla `movies` se crean al iniciar la aplicación.

## Acceso de demostración

La ruta de inicio de sesión usa estas credenciales de demostración:

```text
Correo: hdezroberto107@gmail.com
Contraseña: 123
```

El login devuelve un token JWT. El frontend lo conserva en la sesión actual del navegador y lo envía como `Authorization: Bearer <token>` al consultar el catálogo.

## Endpoints principales

| Método | Ruta | Descripción | Autenticación |
| --- | --- | --- | --- |
| `POST` | `/login` | Inicia sesión y devuelve un token JWT | Credenciales en el cuerpo |
| `GET` | `/movies` | Lista todas las películas | JWT requerido |
| `GET` | `/movies/{id}` | Consulta una película por ID | No requerida actualmente |
| `POST` | `/movies` | Crea una película | No requerida actualmente |
| `PUT` | `/movies/{id}` | Actualiza una película | No requerida actualmente |
| `DELETE` | `/movies/{id}` | Elimina una película | No requerida actualmente |

Ejemplo de cuerpo para crear o actualizar una película:

```json
{
  "title": "El Padrino",
  "overview": "Una película dirigida por Francis Ford Coppola.",
  "year": 1972,
  "rating": 9.2,
  "category": "Crimen"
}
```

Al crear una película, `id` es opcional; si no se envía, SQLite lo asigna automáticamente.

## Frontend

La interfaz está en `frontend/index.html` y FastAPI la sirve en `/`. Desde ella se puede iniciar sesión, listar y buscar películas, abrir formularios para crear o editar registros y eliminar películas.

## Despliegue en Render

Conecta el repositorio de GitHub como un **Web Service** y configura:

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`

Al terminar el despliegue, abre la URL del servicio. La interfaz estará en `/` y Swagger en `/docs`.

## Nota sobre autenticación

En la versión actual, solo `GET /movies` exige JWT. Las rutas de crear, consultar por ID, actualizar y eliminar no requieren autenticación. Las credenciales y la clave JWT están definidas directamente en el código para la demostración; antes de usar la aplicación en producción, deben moverse a variables de entorno y proteger todas las rutas que modifican datos.
