# Guía GitHub

## Flujo de trabajo

1. Crear una rama para cada feature:
   ```bash
git checkout -b feature/nueva-caracteristica
```
2. Usar commits convencionales:
   - `feat:` nueva funcionalidad
   - `fix:` corrección de bug
   - `docs:` cambios en documentación
   - `chore:` tareas internas
3. Abrir Pull Request con descripción clara y pruebas realizadas.

## Estructura del repositorio

- `backend/` - Backend FastAPI
- `frontend/` - Interfaz web PWA
- `docker-compose.yml` - Desarrollo con PostgreSQL
- `docker-compose.synology.yml` - Synology / SQLite
- `.env.example` - Variables de entorno

## GitHub Actions

- Agregar workflow para ejecutar `pytest` y validar lint.
- Ejecutar pruebas en cada PR.

## Recomendaciones

- Mantener `main` siempre desplegable.
- Revisar cambios de dependencias.
- Usar issues para bugs y mejoras.
