# de-lab

Laboratorio local de ingeniería de datos: entorno reproducible para el roadmap
Data Engineer (Python · SQL · DuckDB · Spark · dbt).

## Qué contiene

- Paquete Python en `src/de_lab/` con configuración leída del entorno (`load_settings`).
- Tests con Pytest, lint y formato con Ruff, hooks con pre-commit.
- CI en GitHub Actions: lint + tests en cada push.

## Arranque rápido

```bash
uv sync --dev
uv run pre-commit install
uv run pytest -q
```
---
## Estructura

```
src/de_lab/     código del paquete
tests/          tests de Pytest
configs/        .env.example (los secretos van en configs/.env, ignorado)
sql/            consultas y modelos SQL
docker/         docker-compose y servicios locales
.github/        workflows de CI
```

## Flujo

```mermaid
flowchart LR
    A[uv sync] --> B[Ruff + Pytest]
    B --> C[pre-commit]
    C --> D[push a GitHub]
    D --> E[GitHub Actions: CI verde]
```

## Entorno

- Python 3.13 (gestionado por `uv`, fijado en `.python-version`).
- Dependencias bloqueadas en `uv.lock`.
