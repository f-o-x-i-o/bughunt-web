# bughunt-web

Skill para cazar bugs críticos de comportamiento en una app web propia, sobre un entorno de prueba, y reportar sólo los confirmados como issues. Está escrito para un agente de IA (Claude, Codex u otro): pide capacidades (un navegador, un agente nuevo, crear issues, publicar una página) y no herramientas de un producto en particular.

Versión 2.2 (2026-12-18).

## Qué trae

| Archivo | Para qué |
|---|---|
| `SKILL.md` | El método completo. Es lo único que hace falta instalar como skill. |
| `agentes/bughunt-cazador.md` | Ficha del cazador: un agente con lista cerrada de herramientas, sólo el navegador. |
| `plantillas/config.yaml` | Configuración común: app, entorno de prueba, credenciales por referencia, carpetas, cadencia, herramienta y modelo por rol, sitios permitidos. |
| `plantillas/config-director.yaml` | Lo que sólo ven el director y el generador: repo de la app y carpeta de la justificación. |
| `plantillas/bitacora.md` | Esqueleto de la bitácora, la memoria de cada app. |
| `plantillas/encargo-tarea-programada.md` | Encargo listo para una tarea programada en rol director. |
| `plantillas/lote-hipotesis.md` | Formato del lote de hipótesis que escribe el generador. |
| `dashboard/datos_dashboard.py` | Lee las ejecuciones de la bitácora y la configuración, y escribe los dos CSV del dashboard. |
| `dashboard/pagina_dashboard.html` | Página de ejemplo para un dashboard de tipo Data de Claude. |
| `dashboard/ACTUALIZAR.md` | Cómo actualizar el dashboard después de cada corrida. |
| `docs/onboarding-navegador.md` | Guía con capturas para preparar el navegador del cazador la primera vez. |
| `docs/configuracion.md` | Todos los campos de la configuración y cuáles son obligatorios. |
| `docs/mejora-continua.md` | Ciclo de mejora del skill: qué se captura, qué mide la retro y formato de la propuesta. |

Lo propio de cada app (configuración real, bitácora, hipótesis, evidencia) no va en este repo: vive en la carpeta de estado de esa app.

## Idea central

Cuatro roles y un muro entre ellos.

| Rol | Ve el código | Usa la app |
|---|---|---|
| Director | sí | no |
| Generador | sí | no |
| Cazador | no | sí |
| Verificador | no | sí |

El generador lee el código y escribe hipótesis de bugs como pruebas de usuario, sin rutas, nombres de funciones ni fragmentos. El cazador nunca ve el código: primero caza a ciegas con sus propias hipótesis y recién después abre el lote. Así la parte que actúa como usuario no se sesga.

## Cómo empezar

Sirve para sumarlo a un proyecto que ya existe, sin tocar la app.

1. Instalá `SKILL.md` como skill en tu herramienta.
2. Creá una carpeta de estado fuera del repo de la app y copiá ahí `plantillas/config.yaml` y `plantillas/bitacora.md`. Completá los campos obligatorios (`docs/configuracion.md`); lo que falte, el skill lo pide todo junto al empezar.
3. Copiá `plantillas/config-director.yaml` a una carpeta aparte que los cazadores no puedan leer.
4. Copiá `agentes/bughunt-cazador.md` a `.claude/agents/` del repo que clona tu proyecto.
5. Prepará el navegador del cazador con `docs/onboarding-navegador.md` y corré la prueba de límites.
6. Para una caza a mano, pedí: "corré un bughunt sobre https://app.ejemplo.com". Para que corra sola, creá una tarea programada con `plantillas/encargo-tarea-programada.md`.

Las credenciales nunca se escriben en la configuración: sólo se anota dónde vive cada una.

## Dashboard

`python3 dashboard/datos_dashboard.py <carpeta de estado> <carpeta de salida>` genera `ejecuciones.csv` y `config.csv`. Muestra bugs por día en tres niveles (crítica, alta, media) y debajo el acumulado, que se aplana cuando la app se estabiliza.

## Mejora continua

El skill se corrige con evidencia: las lecciones se anotan en la bitácora, una retro semanal propone como máximo tres cambios, cada uno atado a su evidencia, y una persona los aprueba. Una queja sola no es una regla.

## Seguimiento de issues cerrados

Un issue cerrado no cuenta como arreglado hasta que se vuelve a probar. En cada corrida el skill revisa los issues que abrió y que se cerraron, repite sus pasos en el entorno de prueba y anota el veredicto: verificado, sigue fallando (se comenta y, si se repite, se reabre) o no se pudo reverificar.
