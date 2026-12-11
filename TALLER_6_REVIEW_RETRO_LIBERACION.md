# Taller 6: Sprint Review, Retrospective y Liberación Segura en Continuous Deployment

**Repositorio:** `darioHer/Tests-and-Build-TBD`  
**Tablero Miro:** `https://miro.com/app/board/uXjVEEeTmGg=/`  
**Autor:** Dario Her

---

## 1. Adaptación del Sprint Review al Continuous Deployment

### 1.1 Principios del nuevo Review
| Review clásico | Review en CD + TBD |
| :--- | :--- |
| Demo del incremento al final del sprint | Demo de lo que ya está (o puede estar) en producción |
| Todo o nada | Valor incremental protegido con Feature Toggles |
| Feedback tardío al cierre del sprint | Feedback continuo + validación empírica real |
| Enfocado en "qué construimos" | Enfocado en "qué valor recibieron los usuarios" |

### 1.2 Simulación de Sprint Review (sobre nuestro proyecto real)
Se seleccionaron 2 incrementos reales ya integrados en `main`:

1. **Incremento A (`#2` + `#3`): Operación `resta()` y endpoint `/api/resta` detrás de `resta_enabled`**
   - **Problema que resuelve:** Permite a los usuarios ejecutar restas en la calculadora sin riesgo de exponer cambios incompletos en producción.
   - **Estado actual:** Desplegado en `main` con el Feature Toggle `resta_enabled = OFF` (rollout 0%).
   - **Demo en vivo (Render + ConfigCat):**
     - Con `resta_enabled = OFF`: `GET /api/resta?a=5&b=3` responde `HTTP 403` (`enabled: false`), sin afectar `/api/suma`.
     - Se conmuta `resta_enabled = ON` en ConfigCat: sin nuevo commit ni redeploy, `GET /api/resta?a=5&b=3` responde `HTTP 200` con `resultado: 2`.
   - **Evidencia técnica:** 10 pruebas automáticas en verde en GitHub Actions (`ruff` + `pytest`) e imagen Docker publicada en GHCR.
   - **Pregunta al PO/Stakeholder:** *"¿El comportamiento de `/api/resta` cumple lo esperado para iniciar rollout interno al 10%?"*

2. **Incremento B (Taller 3): Auto-deploy declarativo (`render.yaml`) + Health Check `/health`**
   - **Problema que resuelve:** Elimina despliegues manuales y verifica automáticamente que el servicio responde `HTTP 200 OK` tras cada merge a `main`.
   - **Estado actual:** Activo para el 100% del servicio (`autoDeploy: true`).
   - **Evidencia técnica:** `test_health_endpoint` en CI y verificación continua en `/health`.

---

## 2. Adaptación de la Sprint Retrospective

### 2.1 Nuevos focos obligatorios (Métricas reales de `Tests-and-Build-TBD`)
- **Salud del Pipeline:**
  - Builds rotos en `main`: **0** (todas las ejecuciones de `Test and Build` en verde).
  - Tiempo promedio del CI: **~10s** (`test`) y **~25–30s** (`build_and_push`).
  - Rollbacks requeridos: **0**.
- **Disciplina TBD:**
  - Integraciones a `main`: **5 Pull Requests** pequeños y atómicos (`#1`, `#5`, `#6`, `#7`, `#11`).
  - Ramas con vida > 1 día: **0** (todas eliminadas inmediatamente tras el merge).
  - Uso de Feature Toggles: Correcto (`resta_enabled` con fallback seguro en `OFF`).
- **Flujo de valor:**
  - Lead Time reducido a minutos gracias a PRs pequeños, CI rápido y Branch Ruleset claro.

### 2.2 Dinámica de Retrospectiva (Matriz Miro — 4 Columnas)
Incluyendo el aprendizaje del caso práctico de ejemplo (*"Pagos Express"*):
- **🟢 Lo que funcionó bien en el flujo:** Pipeline determinístico (< 1 min), Branch Ruleset activo, imagen Docker automática en GHCR y aislamiento seguro detrás de `resta_enabled`.
- **🟡 Lo que generó fricción:** Revisiones manuales de PRs que pueden retrasar integraciones; en el caso de ejemplo (*Pagos Express*), presión comercial por activar en viernes sin observabilidad.
- **🔴 Lo que rompió el flujo o generó miedo:** Riesgo de tests *flaky* (que en el caso de ejemplo dejaron una rama viva 4 días), fallos de *health check* sin auto-rollback y acumulación de toggles obsoletos (> 45 días).
- **🚀 Acciones de mejora (máximo 3 concretas):**
  1. **Cuarentena inmediata de tests *flaky* y auto-rollback en Render** ante fallos de `/health` *(Responsable: Developers)*.
  2. **Higiene de toggles en el DoD:** Todo toggle con más de 30 días en 100% entra obligatoriamente al backlog como tarea de limpieza *(Responsable: Equipo / PO)*.
  3. **Observabilidad en el DoR de liberación:** Ningún toggle se enciende a usuarios externos sin métricas activas de errores HTTP 5xx y latencia *(Responsable: PO + Developers)*.

---

## 3. Liberación Segura de Valor

### 3.1 Estrategia controlada para `resta_enabled`
1. **Fase 0 — Interno (Día 1):** Activación al 100% solo para el equipo (Developers, QA, PO).
2. **Fase 1 — Canary 10% (Día 2):** Activación al 10% de usuarios en horario laboral diurno (nunca viernes tarde).
3. **Fase 2 — Escalado progresivo (Día 3–4):** Subir a 50% y luego 100% si las métricas siguen sanas.
4. **Plan de observación (24–48 horas):** Monitorear tasa de errores HTTP 5xx (umbral < 1%), latencia p95 (< 800 ms) y estado de `/health`.
5. **Criterio de Rollback inmediato:** Si los errores superan el 1% o falla `/health`, se apaga `resta_enabled` a `OFF` en ConfigCat en menos de 60 segundos sin necesidad de redeploy.

### 3.2 Resolución del Caso de Ejemplo ("Pagos Express" — `pagos-express-v1`)
- **Decisión ante la solicitud de activar al 20% el viernes:** **RECHAZAR.**
- **Justificación:** No hay métricas de conversión ni tasa de error instrumentadas, hubo una caída reciente de 11 minutos en el *health check*, no se despliega antes del fin de semana sin guardia, y primero debe corregirse el test *flaky* y limpiar los 3 toggles con > 45 días de antigüedad.

---

## 4. Ronda Final y Cierre
> *"En nuestro próximo Review ya no mostramos capturas locales al final del sprint, sino valor real en producción detrás de Feature Toggles; y en la Retrospectiva protegemos la salud del pipeline, la integración diaria y la limpieza de toggles."*

- **Checklist de Fase 1:** ✅ 100% Cerrado.
