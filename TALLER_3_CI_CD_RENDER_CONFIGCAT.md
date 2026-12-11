# Taller 3 – CI/CD + Render + ConfigCat + DoD Final

**Repositorio:** `darioHer/Tests-and-Build-TBD`  
**Autor:** Dario Her

---

## Bloque 1: Diagnóstico del Pipeline Actual

### A. Flujo actual
`Push / PR` -> `CI (tests + lint + build)` -> `Code Review` -> `Merge a main` -> `Imagen Docker -> GHCR` -> `Auto-deploy (Render)` -> `Feature Toggle (ConfigCat)`

### B. Semáforo del Pipeline
- **🟢 Ya funciona bien:** Linter (`ruff`), pruebas unitarias (`pytest`), Branch Ruleset en `main` y publicación automática de imagen Docker en GHCR.
- **🟡 Parcial / Manual:** Revisión de PRs manual y configuración de secretos en entornos externos (Render / ConfigCat).
- **🔴 Falta completamente (resuelto en este taller):** Auto-deploy declarativo (`render.yaml` con `/health`), pruebas de integración HTTP y gobernanza formal de Feature Toggles.

### C. Preguntas clave
- **¿Cuánto tarda el CI actualmente?** ~10–15 segundos el job `test` y ~25–30 segundos `build_and_push`.
- **¿Qué tan confiable es?** 100% determinístico (sin tests *flaky* gracias a la inyección de `flag_provider`).
- **¿Quién tiene que hacer algo manual después del merge a `main`?** Nadie en la publicación de imagen Docker ni en Render (`autoDeploy: true`); solo el PO decide cuándo encender el Feature Toggle.
- **¿Cuál es el mayor miedo al desplegar?** Exponer una funcionalidad incompleta a usuarios finales; se mitiga manteniendo los toggles en `OFF` por defecto.

---

## Bloque 2: Robustez del CI y Pruebas

### Sección A – Mínimo Viable de Calidad
- **Tests que deben pasar sí o sí:**
  - Linter estático (`ruff check .`).
  - Pruebas unitarias de `Calculator` (`suma`, `resta` ON/OFF).
  - Pruebas de fallback seguro de ConfigCat y endpoint `/health`.
- **Tiempo máximo aceptable del CI:** `2` minutos.

### Sección B – Mejoras realizadas hoy
1. Pruebas de Feature Flag ON/OFF y verificación de clave exacta (`resta_enabled`).
2. Pruebas de resiliencia ante ausencia de `CONFIGCAT_SDK_KEY` o caída de red de ConfigCat.
3. Pruebas de integración Flask para `/health`, `/api/suma` y `/api/resta` (HTTP 403 cuando está apagado).

### Sección C – Acuerdo del equipo
- *"Si el CI está rojo -> se prioriza ponerlo verde antes de seguir con features."* -> **Acordado: Sí**.

---

## Bloque 3: Auto-deploy a Render

### Checklist de configuración (`render.yaml`)
- [x] Repositorio conectado a Render (`darioHer/Tests-and-Build-TBD`)
- [x] Branch: `main`
- [x] Auto-Deploy activado (`autoDeploy: true`)
- [x] Build Command configurado (`pip install -r requirements.txt`)
- [x] Start Command configurado (`gunicorn app:app --bind 0.0.0.0:$PORT`)
- [x] Variables de entorno definidas (`PYTHON_VERSION`, `CONFIGCAT_SDK_KEY`)
- [x] Health Check Path definido (`/health`)
- [x] Endpoint `/health` verificado en CI automatizado

### Decisiones del equipo
- **¿Desplegamos directo a Producción o primero a Staging?** Directo a Producción desde `main`, pero con nuevas funciones protegidas detrás de Feature Flags apagados (`OFF`).
- **¿Quién recibe la notificación si falla el deploy?** Todo el equipo técnico (Developers) vía alertas de GitHub Actions / Render.

---

## Bloque 4: Feature Toggle con ConfigCat

### Configuración
- **Proyecto ConfigCat:** `Tests-and-Build-TBD`
- **SDK integrado:** Sí (`configcat-client>=9.0`)
- **API Key en variable de entorno:** Sí (`CONFIGCAT_SDK_KEY`, nunca hardcodeada en el repositorio)

### Primer Toggle creado
- **Nombre del Toggle:** `resta_enabled`
- **Descripción:** Habilita la operación `resta()` en `Calculator` y en `/api/resta`.
- **Historia relacionada:** `#2` y `#3`
- **Estado inicial:** `OFF` (rollout 0%)

### Demostración de comportamiento
- **Toggle OFF -> Comportamiento observado:** `Calculator.resta()` lanza `FeatureDisabledError` y `/api/resta` responde `HTTP 403` sin afectar `suma()`.
- **Toggle ON -> Comportamiento observado:** `Calculator.resta(5, 3)` retorna `2` y `/api/resta` responde `HTTP 200` inmediatamente sin redeploy.

### Acuerdos de gobernanza
- **¿Quién puede activar/desactivar toggles en producción?** Product Owner (activación de negocio) y Developers (apagado de emergencia / *kill switch*).
- **¿Todo toggle debe tener fecha de limpieza?** **Sí** (máximo 30 días tras alcanzar rollout al 100%).

---

## Cierre Taller 3
- **Ronda final ("¿Qué cambia en mi forma de trabajar?"):** *"Despliego código a `main` todos los días con tranquilidad porque las pruebas automáticas y los Feature Flags protegen al usuario final."*
- **Acciones de seguimiento:**
  - [x] Mantener el CI siempre debajo de 2 minutos.
  - [x] Exigir prueba de `/health` y fallback de flags en cada nuevo endpoint.
  - [x] Auditar y limpiar toggles obsoletos en cada Retrospectiva.
