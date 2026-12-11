# Tests-and-Build-TBD

Repositorio limpio para la implementación práctica paso a paso de **Trunk-Based Development (TBD)**, **Integración y Despliegue Continuo (CI/CD)**, **Feature Flags (ConfigCat)** y **Scrum adaptado**.

## Estructura base del proyecto
- `main.py`: Lógica de negocio (`Calculator`).
- `app.py`: API web ligera en Flask con endpoint `/health`.
- `tests.py`: Pruebas unitarias ejecutadas con `pytest`.
- `Dockerfile`: Empaquetado del servicio para publicación en GHCR.
- `.github/workflows/`: Pipelines de GitHub Actions.
