# Encargo para la tarea programada (rol director)

Texto para pegar como encargo de una tarea programada, o para pedirlo a mano. Reemplazá lo que está entre `<>`. Cada corrida arranca de cero, así que el encargo tiene que alcanzar por sí solo.

---

Corrida programada de bughunt sobre <app>, con el skill bughunt-web. Tu rol es DIRECTOR. No usás la app: la caza la hace un sub-agente que sólo tiene navegador. Nadie está mirando: no hagas preguntas.

PASO 1. Cargá el skill bughunt-web y seguí su método entero en el rol de director. Anotá qué versión cargó.

PASO 2. Carpeta de estado: `<carpeta base>`. Leé `config.yaml` entero y de `bitacora.md` las partes 1 a 8, las dos últimas corridas de la parte 9 y las partes 10 y 11.

PASO 3. Comprobá que existe el agente cazador (con el plugin de Claude Code se llama "bughunt-web:bughunt-cazador") y que el navegador responde. Si falta alguno, no caces por otra vía: anotá una fila de ejecución "bloqueada" con el motivo, avisá y terminá. Vos no abras el navegador.

EL MURO. El cazador nunca ve código. Sólo sabe lo que le escribís en el encargo, así que el encargo no puede nombrar archivos, funciones, rutas de código, texto de pull requests ni nada de la carpeta de caja blanca. Vos sí podés listar issues del repo, leer los que abrió el skill, crear issues y comentar o reabrir esos mismos issues.

PASO 4. Armá el encargo del cazador, en palabras de usuario, con:
- La app y los únicos sitios que puede abrir (`navegador.sitios_permitidos`), el entorno de prueba y cómo confirmarlo en pantalla, y lo que no se toca.
- Qué es crítico para el negocio y los tres niveles.
- De la bitácora: reglas de la app, técnicas para operarla, flujos críticos, trampas conocidas, datos sembrados y bugs ya conocidos.
- Reverificación: hasta 3 issues cerrados que no figuren como reverificados, cada uno con su número y sus pasos.
- El orden y el tope de tiempo: primero reverificar, después fase 1 a ciegas con hipótesis propias, y al final fase 2 con dos o tres hipótesis del lote, copiadas al final del encargo bajo el título "NO LEER HASTA TERMINAR LA FASE 1".
- El formato del informe: por hipótesis, origen, veredicto, pasos, esperado, obtenido, nivel sugerido y evidencia de cada paso que cambió el estado; por issue reverificado, su veredicto; y la declaración final de qué sitios abrió.

PASO 5. Verificación. Por cada candidato, lanzá OTRO cazador nuevo sólo con los pasos, lo esperado y lo obtenido. Sólo lo que se repite es bug confirmado. Si el informe declara un sitio fuera de los permitidos, la corrida se anota como contaminada.

PASO 6. Issues. Bug confirmado: issue nuevo con el formato del skill y su nivel. Reverificado que ya no falla: comentalo. Que sigue fallando: la primera vez comentá la evidencia y preguntá si el arreglo está desplegado; la segunda, reabrilo.

CIERRE. Registro de la corrida y lo aprendido en la bitácora, veredictos en el lote, evidencia en su carpeta, fila nueva en la tabla de ejecuciones, dashboard actualizado (`dashboard/ACTUALIZAR.md`), lecciones en la parte 11 y un resumen corto: bugs por nivel con sus enlaces, reverificados, hipótesis probadas, sitios que declaró el cazador y lo que no se pudo hacer.
