# bughunt-web

Skill para cazar bugs críticos de comportamiento en una app web propia, sobre un entorno de prueba, y reportar sólo los confirmados como issues. Está escrito para un agente de IA (Claude, Codex u otro): pide capacidades (un navegador, un agente nuevo, crear issues, publicar una página) y no herramientas de un producto en particular.

Versión 2.3.0 (2026-12-18). Desde esta versión el repo es también un plugin de Claude Code y su propio marketplace.

## Qué trae

| Ruta | Para qué | De quién |
|---|---|---|
| `skills/bughunt-web/SKILL.md` | El método completo. | Cualquier IA |
| `skills/bughunt-web/plantillas/` | `config.yaml`, `config-director.yaml`, `bitacora.md`, `lote-hipotesis.md` y el encargo de la tarea programada. | Cualquier IA |
| `skills/bughunt-web/dashboard/` | `datos_dashboard.py` (escribe los CSV), página de ejemplo y cómo actualizarlo. | Cualquier IA |
| `skills/bughunt-web/docs/` | Configuración, mejora continua y onboarding del navegador. | Cualquier IA |
| `skills/bughunt-web/adaptadores/claude.md` | Cómo se cubre cada capacidad en Claude (`gh api`, subagentes, artefacto del dashboard). | Claude |
| `agents/bughunt-cazador.md` | El cazador: un agente con lista cerrada de herramientas, sólo el navegador. | Claude |
| `.claude-plugin/` | `plugin.json` y `marketplace.json`. | Claude |

La carpeta `skills/bughunt-web/` se basta sola: es lo único que necesita otra herramienta. Lo propio de cada app (configuración real, bitácora, hipótesis, evidencia) no va en este repo: vive en la carpeta de estado de esa app.

## Instalarlo

### Claude Code: declararlo en el repo que lo usa

En el `.claude/settings.json` del proyecto (se commitea):

```json
{
  "extraKnownMarketplaces": {
    "bughunt": {
      "source": { "source": "github", "repo": "f-o-x-i-o/bughunt-web" },
      "autoUpdate": true
    }
  },
  "enabledPlugins": {
    "bughunt-web@bughunt": true
  }
}
```

Al abrir el proyecto y aceptar la confianza de la carpeta, Claude Code registra el marketplace. Cada persona instala el plugin una vez en su máquina:

```
claude plugin install bughunt-web@bughunt --scope project
```

(`--scope user` lo deja para todos sus proyectos.) Trae el skill `bughunt-web` y el agente `bughunt-web:bughunt-cazador`. No se copia ningún archivo. Si el proyecto tenía una copia del cazador en `.claude/agents/`, borrala: le gana a la del plugin.

**Última versión.** Con `autoUpdate: true` (en marketplaces de terceros viene apagado), Claude Code baja en segundo plano cada versión nueva y la carga en la sesión siguiente o con `/reload-plugins`. Una versión nueva es un cambio de `version` en `.claude-plugin/plugin.json`: los merges a `main` que no la cambian no le llegan a nadie.

**Versión fija.** Fijá el marketplace a un tag o a un commit con `ref`:

```json
"source": { "source": "github", "repo": "f-o-x-i-o/bughunt-web", "ref": "v2.3.0" }
```

Con el SHA completo del commit (40 caracteres) en `ref` queda fijo aunque el tag se mueva; requiere Claude Code 2.1.324 o posterior. Para subir de versión, cambiá el `ref`.

### Claude en la nube (claude.ai)

Las sesiones en la nube de claude.ai (hilos de proyecto, tareas programadas) no leen los marketplaces del `.claude/settings.json` del repo. Ahí agregá el marketplace `f-o-x-i-o/bughunt-web` en los ajustes de plugins de tu cuenta y habilitá `bughunt-web`. Si antes subiste `SKILL.md` a mano como skill de la cuenta, sacalo para no tener dos copias.

### Codex y otras herramientas

Copiá o enlazá `skills/bughunt-web/` donde tu herramienta busca skills. En Codex: `.agents/skills/bughunt-web/` del repo o `~/.agents/skills/bughunt-web/`. El cazador con lista cerrada es de Claude: con otra herramienta armá su equivalente (un agente que sólo tenga el navegador) o seguí la salida que da el skill y anotalo.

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

1. Instalalo (sección anterior).
2. Creá una carpeta de estado fuera del repo de la app y copiá ahí `skills/bughunt-web/plantillas/config.yaml` y `bitacora.md`. Completá los campos obligatorios (`skills/bughunt-web/docs/configuracion.md`); lo que falte, el skill lo pide todo junto al empezar.
3. Copiá `config-director.yaml` a una carpeta aparte que los cazadores no puedan leer.
4. Prepará el navegador del cazador con `skills/bughunt-web/docs/onboarding-navegador.md` y corré la prueba de límites.
5. Para una caza a mano, pedí: "corré un bughunt sobre https://app.ejemplo.com". Para que corra sola, creá una tarea programada con `plantillas/encargo-tarea-programada.md`.

Las credenciales nunca se escriben en la configuración: sólo se anota dónde vive cada una.

## Dashboard

`python3 skills/bughunt-web/dashboard/datos_dashboard.py <carpeta de estado> <carpeta de salida>` genera `ejecuciones.csv` y `config.csv`. Muestra bugs por día en tres niveles (crítica, alta, media) y debajo el acumulado, que se aplana cuando la app se estabiliza.

## Mejora continua

El skill se corrige con evidencia: las lecciones se anotan en la bitácora, una retro semanal propone como máximo tres cambios, cada uno atado a su evidencia, y una persona los aprueba. Una queja sola no es una regla.

## Seguimiento de issues cerrados

Un issue cerrado no cuenta como arreglado hasta que se vuelve a probar. En cada corrida el skill revisa los issues que abrió y que se cerraron, repite sus pasos en el entorno de prueba y anota el veredicto: verificado, sigue fallando (se comenta y, si se repite, se reabre) o no se pudo reverificar.
