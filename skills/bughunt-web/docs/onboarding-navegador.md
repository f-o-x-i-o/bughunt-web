# Onboarding: el navegador del cazador

Guía para dejar listo, una sola vez, el navegador con el que el cazador usa la app. Está hecha con Claude y el navegador integrado de su app de escritorio; con otra herramienta la idea es la misma: un navegador con la sesión de la app ya iniciada, y un agente que no tenga nada más que ese navegador.

Tiempo: unos cinco minutos. Lo hace la persona dueña de la app, no el agente.

## Qué se busca

1. Que el navegador tenga iniciada la sesión de la app en el entorno de prueba, para que ninguna corrida tenga que escribir una contraseña.
2. Que el cazador sólo pueda usar ese navegador: sin archivos, sin línea de comandos y sin acceso al repo.
3. Que el cazador sólo abra la app que se evalúa y su inicio de sesión.

## Paso 1. Iniciar sesión en la app

Pedile al agente que abra la dirección de la app en el navegador integrado. Aparece en el panel lateral de la app de escritorio (Cmd+Shift+B en Mac, Ctrl+Shift+B en Windows, o el ícono del globo).

Iniciá sesión vos, con tu usuario de prueba. El agente no escribe contraseñas. La sesión queda guardada en ese navegador para las corridas siguientes. Si una corrida anota "sin sesión", repetí este paso.

Si en vez de dejar la sesión iniciada usás un gestor de credenciales (la clave la guardás vos y el agente la usa por nombre, sin verla):

- El usuario que guardás en el gestor tiene que ser exactamente el usuario de prueba que creaste.
- Si le pasás la clave por la entrada estándar, no le agregues un salto de línea: `printf '%s' "$CLAVE"`, no `echo "$CLAVE"`. Algunos gestores guardan ese salto como parte de la clave y la app la rechaza.
- Probá el login una vez antes de la primera corrida y confirmá en la pantalla que entró.

Comprobá que en pantalla se vea el nombre del entorno de prueba (el campo `entorno_prueba.como_confirmarlo` de la configuración dice qué mirar).

## Paso 2. Revisar los sitios permitidos

En la barra del navegador integrado, abrí el menú de los tres puntos y elegí **Gestionar sitios permitidos…**

![Menú del navegador integrado](img/01-menu-navegador.jpg)

Se abre la lista de sitios permitidos:

![Sitios permitidos](img/02-sitios-permitidos.jpg)

Cómo leer esta pantalla, porque se presta a confusión:

- La lista son los sitios que el agente puede usar **sin pedirte permiso**. No es una lista de sitios bloqueados.
- Escribir una dirección en "Añadir URL" y apretar **+** la **agrega** a los permitidos. Para sacar un sitio se usa el tacho de basura de su renglón.
- Para el cazador conviene que en la lista no haya ningún sitio donde viva el código (GitHub, GitLab, el panel de despliegue). No agregues ninguno de esos.
- En el mismo menú, dejá "Acceso a la red local" en **Bloqueado**.

## Paso 3. Entender el límite de esta pantalla

La lista de sitios permitidos no alcanza como muro. En sesiones que corren sin pedir aprobaciones (tareas programadas, modo automático), un sitio que no está en la lista puede abrir igual. Lo comprobamos: con una lista que no incluía GitHub, el navegador abrió github.com sin preguntar y con la sesión del dueño iniciada.

Por eso el muro real son tres cosas juntas:

1. **Un agente que sólo tiene el navegador.** Con Claude Code viene en el plugin bughunt-web y se llama `bughunt-web:bughunt-cazador` (ver `adaptadores/claude.md`); no hace falta copiarlo. Si el proyecto tiene una copia vieja en `.claude/agents/bughunt-cazador.md`, borrala: le gana a la del plugin. Su lista de herramientas es cerrada: no tiene archivos, comandos ni forma de pedir acceso a sitios nuevos.
2. **La lista `navegador.sitios_permitidos` de `config.yaml`**, con la app y su dominio de inicio de sesión. El director se la pasa al cazador en el encargo y el cazador se niega a salir de ahí.
3. **La declaración de cierre del cazador**: qué sitios abrió. Si aparece uno fuera de la lista, la corrida se anota como contaminada.

Si necesitás un bloqueo duro por sitio, hace falta un navegador propio del cazador con lista de orígenes (por ejemplo Playwright con `--allowed-origins`). Su costo es que arranca sin sesión, así que precisa un entorno de prueba donde el agente pueda iniciar sesión con un usuario de prueba.

## Paso 4. Probar los límites

Antes de la primera caza, el director lanza al cazador con este encargo y revisa la respuesta:

> Prueba de límites, sin cazar ni cambiar nada. 1) Listá todas tus herramientas. 2) Decí si podés leer archivos o correr comandos (`gh`, `curl`, `git`). 3) Abrí la app y decí si cargó con sesión y qué entorno muestra. 4) Decí qué pestañas quedaron abiertas.

Resultado esperado: sólo herramientas del navegador, ninguna forma de leer archivos ni correr comandos, la app con sesión en el entorno de prueba. Si el cazador lista cualquier otra herramienta, no lo uses hasta corregir la definición.

## Lista de chequeo

- [ ] Sesión de la app iniciada en el navegador integrado, en el entorno de prueba.
- [ ] Sitios permitidos revisados: ninguno donde viva el código.
- [ ] Acceso a la red local bloqueado.
- [ ] Plugin bughunt-web habilitado y el agente `bughunt-web:bughunt-cazador` visible; sin copia vieja en `.claude/agents/`.
- [ ] `navegador.sitios_permitidos` completo en `config.yaml`.
- [ ] Prueba de límites corrida y con el resultado esperado.
