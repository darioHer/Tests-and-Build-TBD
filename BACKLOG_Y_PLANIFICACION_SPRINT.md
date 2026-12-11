# Backlog y Planificación de Sprints Orientada a TBD (Taller 4)

**Repositorio:** `darioHer/Tests-and-Build-TBD`  
**Tablero GitHub Projects:** `TBD Lab - Sprint 1`  
**Autor:** Dario Her

---

## 1. Diagnóstico del Backlog Original (Semáforo TBD)

Se evaluaron las 3 historias originales bajo los 4 criterios de Trunk-Based Development (Tamaño <= 1 día, Verticalidad, Feature Toggle y Validación en producción):

| Historia | Tamaño (<= 1 día) | Verticalidad | Feature Toggle | Validación en prod | Estado |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **#2** `resta()` en Calculator con toggle | Sí | Sí | `resta_enabled` | Sí (CI + `/api/resta`) | 🟢 **Lista para TBD** |
| **#3** Exponer `resta()` detrás del toggle | Sí | Sí | `resta_enabled` (10%) | Sí (`/api/resta` + `/api/flags`) | 🟢 **Lista para TBD** |
| **#4** Multiplicación, división, historial + toggle 100% | No (> 3 días) | Mezcla 3 features | Confuso | Difícil de aislar | 🔴 **Demasiado grande / Riesgosa** |

---

## 2. Re-sliceado Vertical de la Historia #4

Se aplicó **slicing vertical por operación y por Feature Toggle** para dividir la macro-historia `#4` en 3 incrementos atómicos integrables en <= 1 día:

### Incremento 1 (`#8`): Multiplicación básica (backend + UI/API con toggle)
- **Descripción:** Implementar `Calculator.multiplicar(a, b)` y su endpoint protegido.
- **¿Se puede integrar en <= 1 día?** Sí.
- **Feature Toggle:** `multiplicacion_enabled` (rollout interno).
- **Acceptance Criteria verificables en prod/staging:** Retorna el producto aritmético correcto cuando el flag está en ON y retorna HTTP 403 cuando está en OFF.

### Incremento 2 (`#9`): División con validación de división por cero
- **Descripción:** Implementar `Calculator.dividir(a, b)` manejando `b == 0` sin romper la app.
- **¿Se puede integrar en <= 1 día?** Sí.
- **Feature Toggle:** `division_enabled`.
- **Acceptance Criteria verificables en prod/staging:** Retorna divisiones reales válidas y responde error controlado ante divisor cero.

### Incremento 3 (`#10`): Historial de operaciones y rollout 100%
- **Descripción:** Registrar las últimas 5 operaciones exitosas y ejecutar limpieza de toggles antiguos tras alcanzar 100%.
- **¿Se puede integrar en <= 1 día?** Sí.
- **Feature Toggle:** Retiro y limpieza (*clean-up*) de flags anteriores.
- **Acceptance Criteria verificables en prod/staging:** Lista las últimas 5 operaciones y todas las operaciones quedan habilitadas para el 100% de usuarios.

---

## 3. Planificación de Sprint Orientada a Flujo

### Sprint Goal (TBD)
> *"Al final del sprint los usuarios podrán multiplicar y dividir en la calculadora, aunque el historial continúe detrás de toggle."*

### Plan de Integración Diaria
| Ventana | Incremento planeado a `main` | Issue | Estado del Toggle |
| :--- | :--- | :---: | :--- |
| **Día 1–2** | Inc 1: Multiplicación básica (backend + API) | `#8` | `multiplicacion_enabled = OFF -> 10%` |
| **Día 3–4** | Inc 2: División con control de división por cero | `#9` | `division_enabled = OFF -> 10%` |
| **Día 5+** | Inc 3: Historial de operaciones + limpieza de toggles | `#10` | Rollout `100%` y retiro de flags obsoletos |

### Capacidad Realista
- Se reserva tiempo explícito para **Code Reviews prioritarias (< 1 hora)**, ejecución/mantenimiento del CI y atención inmediata a cualquier fallo del pipeline.

---

## 4. Definition of Ready (DoR) Orientada a TBD

Una historia solo ingresa al Sprint Backlog si cumple todos estos criterios:
- [x] **Tamaño:** Sliceada para integrarse a `main` en <= 1 día de trabajo.
- [x] **Acceptance Criteria:** Verificables directamente una vez desplegado (staging/producción).
- [x] **Feature Toggle:** Definido si aplica, incluyendo nombre técnico y estado inicial (`OFF`).
- [x] **Independencia:** Sin dependencias bloqueantes externas sin resolver.
- [x] **Validación:** El equipo entiende exactamente cómo probarla automáticamente en CI.

---

## 5. Acuerdos de Cierre y Acciones Próximo Sprint
1. **Acción 1:** Toda nueva historia debe evaluarse contra los 4 criterios de TBD antes de entrar a Sprint Planning.
2. **Acción 2:** El Sprint Goal se redactará siempre desacoplando despliegue de liberación (*"podrán hacer X, aunque Y siga detrás de toggle"*).
3. **Acción 3:** Si un incremento lleva más de 24 horas sin integrarse a `main`, el equipo detiene trabajo nuevo para re-slicear o destrabar el PR.

### ¿Qué cambia en nuestra próxima Planning?
- Dejamos de estimar bloques grandes para acumular en 2 semanas y planificamos por **cadencia diaria de integración (<= 1 día)** con Feature Flags definidos desde el inicio.
