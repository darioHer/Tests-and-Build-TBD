# Scrum + Trunk-Based Development (TBD) Playbook

**Repositorio:** `darioHer/Tests-and-Build-TBD`  
**Autor:** Dario Her  
**Taller 1:** Adaptación de Scrum a entornos de Despliegue Continuo (CD) y Trunk-Based Development (TBD)

---

## 1. Diagnóstico del Flujo Actual (Semáforo)

Flujo actual del equipo en el repositorio:

```text
Commit -> Pull Request -> CI (GitHub Actions: ruff + pytest) -> Code Review -> Merge a main -> Imagen Docker (GHCR) -> Deploy (Render)
```

### Semáforo del Flujo
- **🟢 Lo que ya funciona bien:**
  - Pipeline automatizado en GitHub Actions (`ci.yaml`) con linter (`ruff`) y pruebas unitarias (`pytest`) ejecutándose en menos de 15 segundos.
  - Publicación automática de imagen Docker en GitHub Container Registry (`ghcr.io`) tras cada merge a `main`.
  - Protección de rama `main` mediante Branch Ruleset (PR obligatorio, check `test` requerido, bloqueo de *force push*).
- **🟡 Lo que genera fricción:**
  - Esperas manuales en la revisión de Pull Requests que retrasan la integración diaria a `main`.
  - Validación de despliegue continuo todavía en proceso de automatización hacia Render.
- **🔴 Lo que rompe el flujo o genera miedo:**
  - Miedo a romper `main` o producción al subir historias grandes sin desacoplar despliegue (*deploy*) de liberación (*release*) mediante Feature Flags.
  - Falta de métricas de observabilidad y retiro periódico de toggles antiguos.

### Respuestas rápidas del diagnóstico
- **¿Cuánto tiempo vive normalmente una rama?** Objetivo estricto: **< 24 horas**.
- **¿Qué tan seguido integramos realmente a `main`?** Al menos **1 integración diaria** por incremento pequeño.
- **¿Nuestro DoD actual incluye "está en `main` y es desplegable"?** Sí, a partir de este Playbook es requisito obligatorio.

---

## 2. Roles Adaptados a TBD + Continuous Deployment

| Rol | Responsabilidades en TBD + CD | Compromiso concreto (Post-it) |
| :--- | :--- | :--- |
| **Product Owner (PO)** | Prioriza por valor de negocio, riesgo de despliegue y tamaño de lote pequeño (*batch size*). Participa en el sliceado vertical y autoriza el encendido/apagado de Feature Toggles. | *"Dividiré las historias en incrementos verticales de <= 1 día y definiré el Feature Toggle antes de iniciar el sprint."* |
| **Developers** | Responsabilidad colectiva de mantener `main` siempre verde y desplegable. Integran cambios pequeños diariamente y asumen ownership del pipeline CI/CD. | *"No dejaré ramas abiertas más de 24 horas, priorizaré arreglar cualquier CI rojo y revisaré PRs en menos de 1 hora."* |
| **Scrum Master (SM)** | Facilita la disciplina de integración diaria, elimina el miedo a romper `main` y protege tiempo del sprint para mejorar la estabilidad del pipeline. | *"En la Daily preguntaré: ¿qué integramos hoy a `main` y qué necesitamos para hacerlo seguro?, y eliminaré cuellos de botella en PRs."* |

---

## 3. Artefactos y Ceremonias Adaptados

| Artefacto / Ceremonia | Versión clásica | Adaptación TBD + CD |
| :--- | :--- | :--- |
| **Product Backlog** | Lista priorizada de historias | Historias sliceadas (<= 1 día) + estrategia de Feature Toggle + criterios verificables en producción |
| **Sprint Backlog** | Trabajo acumulado para el sprint | Trabajo planificado para integrarse diariamente a `main` |
| **Incremento** | Entregado al final del sprint | Cualquier commit en `main` que pasa CI es un Incremento potencialmente desplegable |
| **Daily Scrum** | Qué hice / qué haré / impedimentos | **¿Qué voy a integrar hoy a `main` y qué necesito para que sea seguro?** |
| **Sprint Review** | Demo local al final del sprint | Demo en vivo de lo que ya está en producción (activando el Feature Toggle) + feedback real |
| **Sprint Retrospective** | Mejorar el proceso general | Mejorar el flujo de valor, la salud del pipeline CI/CD y la disciplina diaria de TBD |

### Actividad "Traduce tu realidad" — Caso aplicado (Issue #2)
- **Historia seleccionada:** `#2 feat: agregar método resta() a Calculator con toggle de feature desactivado`.
- **Cómo cambia el Sprint Review:** En lugar de esperar dos semanas, el código de `resta()` se integra a `main` el mismo día detrás de un Feature Flag apagado y se demuestra al Product Owner activando el toggle en vivo sin riesgo de regresión.
- **Cómo cambia la Sprint Retrospective:** Se audita que la rama `feature/resta-calculator` vivió menos de 24 horas, que el CI permaneció en verde y se agenda la limpieza futura del toggle una vez completado el rollout al 100%.

---

## 4. Principios Acordados y Reglas de Oro

### Principios del equipo (máximo 5)
1. **`main` siempre desplegable:** Ningún código roto entra a la rama principal.
2. **Ramas de vida corta:** Toda rama de trabajo vive menos de 24 horas y se elimina tras el merge.
3. **CI sagrado:** Si el pipeline falla, arreglarlo tiene máxima prioridad sobre cualquier nueva feature.
4. **Desacoplar deploy de release:** Toda funcionalidad incompleta se protege detrás de un Feature Toggle (ConfigCat).
5. **Lotes pequeños y verticales:** Preferimos múltiples integraciones pequeñas y seguras antes que PRs gigantes.

### Definition of Done (DoD) Preliminar
- [x] Rama de vida corta (< 24 horas) integrada vía Pull Request.
- [x] Linter (`ruff`) y pruebas unitarias (`pytest`) pasando en verde en GitHub Actions.
- [x] Funcionalidad incompleta protegida detrás de Feature Toggle (cuando aplique).
- [x] Imagen Docker construida y publicada automáticamente en GHCR tras merge en `main`.
- [x] Issue cerrado/movido en el tablero de GitHub Projects (`TBD Lab - Sprint 1`).

### Decisiones Pendientes
- Conectar auto-deploy de `main` a Render con Health Check `/health` (Taller 3).
- Integrar SDK de ConfigCat con variable de entorno `CONFIGCAT_SDK_KEY` (Taller 3).
- Formalizar Definition of Ready (DoR) y re-slicear la historia `#4` (Taller 4).


---

## 5. Definition of Ready (DoR) para TBD (Actualización Taller 4)
- [x] Sliceada para integrarse a `main` en <= 1 día.
- [x] Criterios de aceptación verificables en producción/staging.
- [x] Feature Toggle definido con nombre técnico (si aplica).
- [x] Sin dependencias bloqueantes externas.
- [x] Estrategia de pruebas automáticas acordada por el equipo.

## 6. Planificación Orientada a Flujo (Taller 4)
- **Sprint Goal:** *"Al final del sprint los usuarios podrán multiplicar y dividir en la calculadora, aunque el historial continúe detrás de toggle."*
- **Día 1–2:** Integración de Incremento 1 (`#8` Multiplicación).
- **Día 3–4:** Integración de Incremento 2 (`#9` División con validación de cero).
- **Día 5+:** Integración de Incremento 3 (`#10` Historial y limpieza de toggles).

## 7. Acuerdos de Cierre y Acciones Próximo Sprint (Taller 4)
- **Acción 1:** Evaluar toda historia nueva contra los 4 criterios de TBD antes de Planning.
- **Acción 2:** Redactar el Sprint Goal desacoplando despliegue técnico de liberación al usuario.
- **Acción 3:** Si una rama/incremento supera 24 horas sin integrarse, detener tareas nuevas para ayudar a re-slicear o revisar el PR.


---

## 8. Ceremonias de Cierre y Política de Liberación Segura (Playbook v3.0 — Taller 6)

### Formato oficial del Sprint Review (CD + TBD)
1. Problema de usuario que resuelve el incremento.
2. Estado actual (100% activo o detrás de Feature Toggle).
3. Demo en vivo sobre el entorno desplegado (Render + conmutación ON/OFF en ConfigCat).
4. Evidencia técnica / métrica de valor.
5. Validación directa con el PO/Stakeholder antes de escalar el rollout.

### Formato oficial de la Sprint Retrospective
- Inspección obligatoria de 3 ejes: **Salud del Pipeline** (CI, deploys, rollbacks), **Disciplina TBD** (integraciones diarias, ramas < 24h, toggles) y **Flujo de Valor** (Lead Time).
- Dinámica en Miro con 4 columnas (🟢 Funciona bien, 🟡 Fricción, 🔴 Rompió el flujo, 🚀 Máximo 3 acciones concretas).

### Política de Liberación Segura
- Rollout progresivo obligatorio: **Interno -> Canary 10% -> 50% -> 100%** (nunca activar a usuarios externos en viernes sin guardia ni sin métricas de HTTP 5xx y latencia).
- **Kill Switch / Rollback:** Si los errores superan 1% o falla `/health`, apagar el Feature Toggle en ConfigCat (< 60 segundos, sin redeploy).
- **Higiene de Toggles:** Limpiar todo toggle que lleve > 30 días al 100%.

**Checklist de Fase 1 -> ✅ 100% Cerrado (Playbook v3.0 Oficial)**
