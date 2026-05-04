# Mantenimiento

## Monitoreo

- Revisar logs de Docker.
- Verificar salud de servicios con `/health` y `/api/health`.

## Actualización de dependencias

- Backend: actualizar `backend/requirements.txt`.
- Frontend: revisar optimizaciones de assets.
- Usar `pip` y `docker compose` para reconstruir.

## Seguridad

- Cambiar `SECRET_KEY` antes de producción.
- No subir `.env` al repositorio.
- Revisar permisos de contenedores y red.

## Backup y restauración

- Copiar `backend/data/cancionero.db` para SQLite.
- Guardar configuración `.env`.
- Restaurar con los datos y ejecutar `docker compose up -d`.
