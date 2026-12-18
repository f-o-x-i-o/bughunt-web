# bughunt-web

Skill para cazar bugs críticos de comportamiento en una app web propia, sobre un entorno de prueba, y reportar sólo los confirmados como issues. Está escrito para un agente de IA (Claude, Codex u otro): pide capacidades (un navegador, un agente nuevo, crear issues, publicar una página) y no herramientas de un producto en particular.

Versión 2.2 (2026-12-18).

## Qué trae

- `SKILL.md`: el método completo. Es el único archivo que hace falta instalar como skill.
- `plantillas/config.yaml`: configuración común (app, entorno de prueba, credenciales por referencia, carpetas, corridas por día, herramienta y modelo por rol).
- `plantillas/config-director.yaml`: lo que sólo ven el director y el generador (repo de la app, carpeta de la justificación).
- `plantillas/bitacora.md`: esqueleto de la bitácora, que es la memoria de cada app.
- `agentes/bughunt-cazador.md`: definición del cazador como agente con lista cerrada de herramientas (sólo el navegador).
- `docs/onboarding-navegador.md`: guía con capturas para preparar el navegador la primera vez.
- `dashboard/datos_dashboard.py`: lee la tabla de ejecuciones de la bitácora y la configuración, y escribe dos CSV (bugs por día y acumulado; estado de la configuración).
- `dashboard/pagina_dashboard.html`: página de ejemplo para un dashboard de tipo Data de Claude. En otra herramienta, cualquier gráfico sobre los dos CSV sirve.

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

1. Instalá esta carpeta como skill en tu herramienta.
2. Creá una carpeta de estado fuera del repo de la app y copiá ahí `plantillas/config.yaml` y `plantillas/bitacora.md`. Completá los campos obligatorios; lo que falte, el skill lo pide todo junto al empezar.
3. Copiá `plantillas/config-director.yaml` a una carpeta aparte que los cazadores no puedan leer.
4. Dejá listo el navegador del cazador con la guía [docs/onboarding-navegador.md](docs/onboarding-navegador.md): sesión de la app, sitios permitidos y el agente que sólo tiene navegador (`agentes/bughunt-cazador.md`).
5. Pedí: "corré un bughunt sobre https://app.ejemplo.com".

Las credenciales nunca se escriben en la configuración: sólo se anota dónde vive cada una.

## Dashboard

`python3 dashboard/datos_dashboard.py <carpeta de estado> <carpeta de salida>` genera `ejecuciones.csv` y `config.csv`. Muestra bugs por día en tres niveles (crítica, alta, media) y debajo el acumulado, que se aplana cuando la app se estabiliza.

## Mejora continua

El skill se corrige con evidencia: las lecciones se anotan en la bitácora, una retro semanal propone como máximo tres cambios, cada uno atado a su evidencia, y una persona los aprueba. Una queja sola no es una regla.

## Seguimiento de issues cerrados

Un issue cerrado no cuenta como arreglado hasta que se vuelve a probar. En cada corrida el skill revisa los issues que abrió y que se cerraron, repite sus pasos en el entorno de prueba y anota el veredicto: verificado, sigue fallando (se comenta y, si se repite, se reabre) o no se pudo reverificar.
