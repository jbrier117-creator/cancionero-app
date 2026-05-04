# Guía de instalación en Synology

## Requisitos previos

- Docker y Docker Compose instalados en Synology.
- Carpeta de proyecto accesible en un volumen compartido.

## Pasos de instalación

1. Copiar el repositorio a una carpeta en Synology.
2. Crear un archivo `.env` a partir de `.env.example`.
3. Generar un `SECRET_KEY`: 
   ```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```
4. Editar `.env` con valores reales.
5. Iniciar los servicios:
   ```bash
docker compose -f docker-compose.synology.yml up -d --build
```

## Acceso

- Frontend: `http://<synology-ip>`
- API: `http://<synology-ip>:8000/api`

## Actualización

1. Detener los contenedores:
   ```bash
docker compose -f docker-compose.synology.yml down
```
2. Actualizar código.
3. Reconstruir e iniciar de nuevo.

## Backup

- Guardar `backend/data/cancionero.db`.
- Guardar archivo `.env` seguro.
