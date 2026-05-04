# Cancionero App

Cancionero App es una aplicación web self-hosted para gestionar canciones, categorías y setlists. Incluye backend con FastAPI, frontend PWA, Docker Compose para desarrollo y una opción de despliegue en Synology.

## Características

- Gestión de canciones y categorías
- Creación de setlists por fecha
- Autenticación JWT
- Roles de usuario (admin/user)
- PWA instalable con soporte offline básico
- Docker Compose para PostgreSQL y Synology/SQLite
- Health checks API

## Estructura del proyecto

```
cancionero-app/
├── backend/
│   ├── app/
│   │   ├── core/
│   │   ├── models/
│   │   ├── routers/
│   │   ├── schemas/
│   │   └── services/
│   ├── data/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── requirements-dev.txt
├── frontend/
│   ├── css/
│   ├── js/
│   ├── Dockerfile
│   ├── index.html
│   └── nginx.conf
├── docker-compose.yml
├── docker-compose.synology.yml
├── Dockerfile.synology
├── .env.example
├── .gitignore
├── .dockerignore
├── GUIA_GITHUB.md
├── GUIA_SYNOLOGY.md
├── MANTENIMIENTO.md
└── LICENSE
```

## Instalación rápida

### Desarrollo local

```bash
git clone https://github.com/jbrier117-creator/cancionero-app.git
cd cancionero-app
cp .env.example .env
# Generar SECRET_KEY seguro
python -c "import secrets; print(secrets.token_urlsafe(32))"
# Instalar dependencias backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Docker Compose (PostgreSQL)

```bash
cp .env.example .env
# Editar .env con SECRET_KEY y credenciales
docker compose up -d --build
```

### Ejecutar pruebas

```bash
pytest
```

### Synology / SQLite

```bash
cp .env.example .env
# Editar .env con SECRET_KEY
docker compose -f docker-compose.synology.yml up -d --build
```

## Endpoints principales

- `GET /health` - health check público
- `GET /api/health` - health check API
- `POST /api/auth/register` - registrar usuario
- `POST /api/auth/login` - autenticación JWT
- `GET /api/auth/me` - usuario actual
- `GET /api/songs` - listar canciones
- `POST /api/songs` - crear canción
- `PUT /api/songs/{id}` - actualizar canción
- `DELETE /api/songs/{id}` - eliminar canción
- `GET /api/setlist` - listar setlists
- `POST /api/setlist` - crear setlist

## Licencia

Este proyecto está bajo licencia MIT.
