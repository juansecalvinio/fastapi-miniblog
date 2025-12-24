# Mini Blog API - FastAPI

API REST simple para gestionar posts de un blog, construida con FastAPI.

## Requisitos previos

- Python 3.8 o superior

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd fastapi-miniblog
```

### 2. Crear el entorno virtual

```bash
python3 -m venv venv
```

### 3. Activar el entorno virtual

**En macOS/Linux:**
```bash
source venv/bin/activate
```

**En Windows:**
```bash
venv\Scripts\activate
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

## Ejecutar el proyecto

Una vez instaladas las dependencias, ejecuta:

```bash
fastapi dev main.py
```

La API estará disponible en: `http://127.0.0.1:8000`

## Documentación interactiva

FastAPI genera automáticamente documentación interactiva:

- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## Endpoints disponibles

- `GET /` - Mensaje de bienvenida
- `GET /posts` - Listar todos los posts (con búsqueda opcional)
- `GET /posts/{post_id}` - Obtener un post específico
- `POST /posts` - Crear un nuevo post
- `PUT /posts/{post_id}` - Actualizar un post existente
- `DELETE /posts/{post_id}` - Eliminar un post existente

## Desactivar el entorno virtual

Cuando termines de trabajar:

```bash
deactivate
```
