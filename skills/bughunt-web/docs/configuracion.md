# Configuración

Dos archivos, separados por quién los puede leer. Las plantillas están en `plantillas/`. Al empezar cada corrida el skill revisa que estén los campos obligatorios de su rol y pregunta todo lo que falta en un solo mensaje.

Las credenciales nunca se escriben: se anota el nombre y dónde vive cada una.

## `config.yaml` (lo leen todos los roles)

| Campo | Obligatorio | Qué es |
|---|---|---|
| `app.nombre`, `app.url` | sí | La app que se evalúa |
| `app.otras_urls` | no | Otras entradas de la misma app |
| `entorno_prueba.cuenta` | sí | Cuenta o espacio de prueba con datos inventados |
| `entorno_prueba.como_confirmarlo` | sí | Qué tiene que verse en pantalla antes de operar |
| `roles_de_prueba` | no | Cuentas disponibles para probar permisos |
| `credenciales` | no | Nombre y dónde vive cada una, sin claves |
| `carpetas.base` | sí | Carpeta de estado, fuera del skill y del repo de la app |
| `carpetas.salida_local` | no | Dónde dejar archivos de salida |
| `ejecucion.corridas_por_dia`, `horarios`, `tope_minutos` | no | Cadencia |
| `ejecucion.por_rol.<rol>` | no | Herramienta, modelo y ajustes que se quieren para cada rol |
| `ejecucion.capacidades` | no | Con qué se cubre cada capacidad: navegador, agente nuevo, issues, publicar |
| `navegador.sitios_permitidos` | sí | Únicos sitios que abre el cazador: la app y su inicio de sesión |
| `navegador.sin_sesion_en` | no | Sitios donde el navegador del cazador no debería tener sesión |
| `niveles` | no | Por defecto crítica, alta y media |
| `muro` | no | `cazador_solo_navegador`, `espacio_aparte` o `por_instruccion` |
| `critico_para_el_negocio` | no | Qué cuenta como crítico en esta app |
| `dashboard` | no | Dirección del dashboard publicado |
| `retro` | no | Cada cuánto se hace la retro |
| `extra` | no | Lo que haga falta y todavía no tenga campo |

## `config-director.yaml` (sólo director y generador)

| Campo | Obligatorio | Qué es |
|---|---|---|
| `repo` | sí | Repo de la app y de los issues |
| `rama` | no | Rama que lee el generador |
| `etiquetas` | no | Etiqueta de cada nivel |
| `carpeta_justificacion` | sí | Carpeta aparte para la justificación de caja blanca |
| `extra` | no | Libre |

Este archivo nunca llega a un cazador ni a un verificador.
