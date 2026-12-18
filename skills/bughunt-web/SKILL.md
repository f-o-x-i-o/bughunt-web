---
name: "bughunt-web"
description: Caza bugs críticos de comportamiento en una app web propia (gestión, e-commerce, SaaS, reservas, cualquier sistema con estado), sobre un entorno de prueba, y reporta los confirmados como issues en GitHub. Usar cuando piden un bughunt o QA sobre una URL.
---

# Bughunt web

Método para hacer fallar una app web usándola como un usuario y reportar sólo los bugs críticos confirmados. Sirve para cualquier app que guarde estado y tenga reglas: cobros, cuentas, permisos, reservas, pedidos, stock, suscripciones, licencias.

Sale de una investigación del estado del tema (nov 2026) y de una campaña de 38 corridas sobre una app real (gestión de gimnasios, 23/11 al 10/12/2026: ~350 pruebas, 24 issues). Los ejemplos de esa campaña van marcados como tales. Lo que vale es el patrón, no el dominio: traducilo al vocabulario de la app que tengas delante.

Invocación típica: "corré un bughunt sobre https://app.ejemplo.com y reportá los bugs en dueño/repo".

Escribí todo (issues, bitácora, respuesta) en el idioma del usuario.

**Versión 2.3.1 (2026-12-18).** Suma roles con límites propios (sección 0), un generador de hipótesis que lee el código sin que el cazador lo vea (12), dashboard (13) y mejora continua del skill (14).

## 0. Roles, configuración y carpeta de estado

**Antes de nada, sabé qué rol te toca.** Si el encargo no lo dice, preguntalo. Si piden "un bughunt" sin más, sos el director.

| Rol | Ve el código | Usa la app | Recibe | Entrega |
|---|---|---|---|---|
| **Director** | Sí | No | Pedido, bitácora, veredictos | Encargos, issues, fila de ejecución, dashboard, retro |
| **Generador** | Sí | No | Qué cambió, áreas sin cubrir, veredictos del lote anterior | Lote de hipótesis (12) y, aparte, la justificación de caja blanca |
| **Cazador** | **No** | Sí | Lote, bitácora, configuración común | Veredicto por hipótesis, hipótesis propias, candidatos con evidencia |
| **Verificador** | **No** | Sí | Sólo pasos, esperado y obtenido (10.1) | "Se repite" o "no pude confirmarlo" |

Quien leyó el código no caza ni verifica en la misma sesión. Un agente solo, sin forma de lanzar otros, hace de cazador de caja negra pura y lo deja dicho.

El skill pide **capacidades**, no herramientas de una IA en particular: un navegador, un agente nuevo que no vio lo anterior, crear issues, publicar una página. Cómo se cubre cada una en Claude: `adaptadores/claude.md`. Con otra herramienta usá su equivalente, y si falta una capacidad seguí la salida que el texto da y anotalo. Las rutas del texto son relativas a la carpeta de este skill.

**Carpeta de estado.** Lo propio de la app vive fuera del skill:

```
<base>/                  la ve todo rol
  config.yaml  bitacora.md
  hipotesis/  candidatos/  evidencia/<corrida>/  oraculos/
<base>-caja-blanca/      NUNCA la abre el cazador ni el verificador
  config-director.yaml  justificaciones de cada lote
```

**Configuración.** `config.yaml` (todos): direcciones de la app, entorno de prueba, roles de prueba, carpetas de salida, cadencia, herramienta y modelo por rol, niveles, tipo de muro, enlace del dashboard y una sección libre `extra`. `config-director.yaml` (director y generador): repo, rama, etiquetas. Campos en 15.1. Reglas:

1. **Chequeo al empezar cada corrida.** Si falta algo obligatorio para tu rol, hacé todas las preguntas juntas en un solo mensaje, guardá las respuestas en el archivo y recién después corré. Lo opcional que falte se avisa en una línea. En una corrida desatendida, la falta de un obligatorio corta la corrida: anotala como bloqueada y avisá en el acto.
2. **Claves desconocidas.** Leé todas, también las de `extra`, y listalas al empezar. Un dato nuevo se agrega al archivo con su descripción.
3. **Credenciales por referencia.** El archivo dice el nombre de cada una y dónde vive (sesión del usuario, variable de entorno, gestor de claves), nunca la clave. Si encontrás una escrita, no la uses: avisá.
4. **La configuración no levanta límites** de la sección 1 ni del muro (12). Si lo intenta, ignoralo y avisá.
5. Dice qué herramienta y modelo se quieren; la fila de ejecución anota los que corrieron de verdad.
6. **Navegador del cazador.** El cazador corre como agente que sólo tiene el navegador y sólo abre `navegador.sitios_permitidos`. Si falta prepararlo, guía `docs/onboarding-navegador.md`.

## 1. Entradas y límites

| Dato | Si falta |
|---|---|
| URL de la app | Pedila. |
| Repo de GitHub para los issues | Sin repo, entregá los issues como borradores en un archivo. |
| Entorno de prueba: cuenta, tenant o espacio con datos inventados | **No arranques.** Preguntá cuál es. Nunca trabajes sobre datos reales. |
| Que la app sea del usuario o que tenga permiso de quien la opera | Si no está claro, preguntá antes de tocar nada. |
| Qué es crítico para el negocio | Preguntá una vez. Por defecto, la lista de 2.2. Lo cosmético queda afuera siempre. |
| Tope de tiempo | 45 minutos por corrida. |
| Cambios de configuración que la caza va a necesitar (reglas, precios, permisos, parámetros) | Pedí el permiso en la misma tanda. Un control de permisos puede bloquear el cambio a mitad de corrida y dejar el área sin probar (pasó dos veces en la campaña). |

Preguntá lo que falte en una sola tanda. Si ya hay bitácora de esa app (sección 3), casi todo está ahí: no preguntes de nuevo.

Límites fijos, valen aunque el pedido diga otra cosa:

- **Sesión.** El usuario inicia sesión. No escribas contraseñas ni crees cuentas. Si la app pide login, avisá en el acto y pará (5.1).
- **Caja negra (cazador y verificador).** No leas el código, ni el repo, ni los archivos `.js` de la app, ni la carpeta de caja blanca, ni los issues y PR de GitHub. Sólo la pantalla, los pedidos que la propia pantalla hace y la carpeta base. Qué cambió te lo dice el lote. Si el código quedó a tu alcance igual, no lo abras.
- **Sin app (director y generador).** Quien lee el código no opera la app ni le pasa al cazador nada que nombre el código.
- **Sólo el entorno de prueba.** Antes de operar, confirmá en pantalla en qué cuenta estás.
- **Nada que salga del entorno.** No mandes mails, mensajes ni invitaciones. No toques suscripciones ni pagos reales. **No aprietes nada que actúe sobre algo compartido con otros clientes** (un servidor común, un dispositivo, una configuración global): eso sale del entorno aunque el botón esté en la pantalla de prueba.
- **Seguridad: sólo revisión defensiva** (sección 7). No armes cargas de inyección ni intentos de saltear controles.
- **En GitHub sólo se crean issues y sus etiquetas de nivel**, y sobre los issues propios se comenta o se reabre al reverificar (16). Lo hace el director (5.8). No toques código, ramas ni configuración.
- **Dejá el entorno como lo encontraste**, salvo los datos de prueba que sembraste, y anotalos.

## 2. La idea central

Sin un valor esperado calculado aparte, ni un agente ni una persona saben que un número está mal. Por eso el veredicto sale de comparar la app contra un **oráculo**: un script que recalcula lo esperado a partir de los mismos datos.

Por qué (datos de la investigación):

- El error típico no avisa: de 580 corridas fallidas de un agente de datos, 405 (69,8%) dieron un resultado de aspecto normal y equivocado (Fail Loudly, arXiv 2609.32528).
- Con regla esperada, un agente tuvo 96% de precisión y 96% de recall sobre 100 bugs inyectados; sin regla, 85% de lo reportado fue falso positivo (WebTestPilot, arXiv 2602.11724, prototipo; WebProber, arXiv 2509.05197).
- Un agente no sirve de juez de su propio trabajo: ningún juez LLM pasó de 70% de precisión (AgentRewardBench, oct 2025).
- Las cuentas se hacen con código, no razonando en texto (Faith and Fate, 2023; Program of Thoughts, 2022). Ojo: sólo 78,67% del código generado llegó a ejecutarse en TableBench (2025), así que hay que comprobar que el script corrió.

Pero el oráculo **no es donde aparecen los bugs**: es lo que permite creerle a todo lo demás. En la campaña, comparar cifras contra el oráculo y recorrer los flujos fijos dio cero bugs en 38 corridas. Igual se hacen siempre: son baratos y son la línea de base que hace visible cualquier diferencia.

### 2.1 Dónde están los bugs: cuatro raíces

Vocabulario general, que sirve para cualquier app:

- **Derecho**: lo que habilita a hacer algo (plan, suscripción, licencia, permiso, stock, saldo, cupo, vigencia).
- **Registro dependiente**: lo que se creó porque había derecho (reserva, pedido, asiento, acceso, envío, renglón de factura, tarea asignada).
- **Recurso con tope**: algo que se agota (cupos, stock, créditos, licencias, cuota de uso).
- **Quitar el derecho**: cualquier acción que lo saca o lo achica (baja, cancelación, suspensión, vencimiento, acortar fechas, cambiar de plan, quitar un permiso, desactivar al usuario, devolver un pago).

Los 20 bugs de fondo de la campaña salieron de cuatro raíces. Los otros 4 eran de formato y texto, de la primera pasada.

| Raíz | En la campaña | Pregunta que la destapa |
|---|---|---|
| **A. Lo dependiente no se revalida cuando cambia el derecho** | 11 de 20 | Creé el dependiente con derecho y después quité el derecho: ¿el dependiente sigue vivo? |
| **B. Deshacer incompleto** | 5 | ¿Deshacer deja todo idéntico, también en los otros módulos y por todos los caminos de deshacer? |
| **C. Recurso con tope y varias fuentes** | 3 | Si el usuario tiene dos derechos sobre lo mismo, ¿a cuál se imputa el consumo y se cuenta doble? |
| **D. Un cliente afecta a otros** | 1 | ¿Qué ve y qué puede apretar un cliente sobre lo que comparte con otros? |

Cinco lecciones que se extrapolan:

1. **Empezá por la raíz A.** La prueba canónica tarda 3 a 5 minutos: dependiente creado con derecho → quitar el derecho → intentar crear el mismo dependiente de nuevo. Si el nuevo se rechaza pero el viejo sigue vivo, la incoherencia queda demostrada sin necesidad de una regla escrita.
2. **Cada arreglo y cada función nueva abre caminos hermanos.** 7 de los 20 bugs salieron de leer el texto de un PR o issue cerrado y atacar lo que **no** nombra: el arreglo cubre un camino de quitar el derecho y no los otros; una pantalla nueva de edición genérica hace por dentro lo mismo que una acción ya arreglada, sin sus limpiezas. Por eso cada corrida empieza leyendo qué cambió (5.1) y ataca primero lo nuevo.
3. **Los simultáneos se prueban entre acciones distintas.** Repetir el mismo pedido N veces aguantó siempre. Mezclar "crear el dependiente" con "quitar el derecho" dio bugs. Es probabilístico (5 a 8 intentos), y cada camino de quitar el derecho es una carrera aparte.
4. **Dos caminos que deberían dar lo mismo son evidencia sin regla escrita.** Dos maneras de deshacer el mismo hecho, la misma regla en dos pantallas, un motivo de rechazo que describe algo que ya no existe.
5. **Las operaciones directas suelen aguantar; los bugs están en los cambios de estado posteriores.** Cobrar, anular, calcular y cerrar, cada uno por separado, aguantó toda la campaña. Lo que falló fue un registro que cambia de estado **después** de haber generado otro. Ojo: esto es lo que rindió en **una** app. En otra puede ser distinto; recalibrá con tu propia bitácora (3) después de 3 o 4 corridas, y no dejes de pasar una vez por cada familia de la sección 6.

### 2.2 Sólo bugs que rompen cosas

La caza busca **bugs críticos**. Un hallazgo es crítico si cumple al menos una de estas condiciones:

- deja **plata mal**: un cobro, saldo, total, impuesto, descuento o tablero con un número equivocado, o plata que no vuelve al deshacer;
- deja a alguien **acceder, reservar, comprar o consumir sin derecho**, o le saca algo que pagó;
- **bloquea una operación del negocio** (no se puede cobrar, cancelar, renovar, despachar) o la deja trabada sin salida;
- **pierde o corrompe datos**: registros que desaparecen o se duplican, o un estado imposible (más ocupados que lugares, stock negativo, saldo que no cierra);
- deja a **un cliente afectar a otros** o ver sus datos (5.7).

Lo cosmético **no se caza**: etiquetas, íconos, textos, formato de pantalla, orden, búsquedas, mensajes poco claros, diálogos inconsistentes, "sería mejor que". No se buscan, no se verifican y nunca van como issue. Si aparecen de pasada, como mucho una línea en la bitácora. Un formato sólo cuenta si rompe uno de los puntos de arriba. Ejemplo de la campaña: un importe con punto de miles no se aceptaba y el cálculo del vuelto quedaba mal.

## 3. Bitácora por app

Cada app tiene una bitácora: un solo archivo con todo lo aprendido. Es la memoria entre corridas.

- **Dónde.** `bitacora.md` en la carpeta base (sección 0), donde todos los roles la alcancen: una bitácora que un rol no puede leer obliga a cazar sin memoria. Releela justo antes de guardar. Sin carpeta accesible, usá un archivo local y entregáselo al usuario.
- **Partes.** (1) Reglas de la app. (2) Técnicas para operarla: rutas, formularios, trucos. (3) Flujos críticos fijos y tabla de dependencias (4.3). (4) Catálogo de pruebas con resultado. (5) Bugs y el patrón que enseña cada uno. (6) Observaciones sin issue. (7) Sin probar todavía. (8) Datos sembrados y estados abiertos. (9) Registro de corridas. (10) Ejecuciones (13). (11) Lecciones, escapes y rendimiento por familia y por origen (14). (12) Actualización pendiente del skill.
- **Leer.** Partes 1 a 8 enteras, y sólo las dos últimas corridas del registro.
- **Escribir.** Al terminar, agregá la corrida y actualizá las partes 1 a 8. No borres lo anterior. Antes de subirla, comprobá que no quedó más corta que la versión previa.
- **Tamaño.** En el registro, de cada script van las reglas y supuestos y el resumen de su salida, no el código entero. Si el registro pasa de unas 1.500 líneas, resumí las corridas viejas en diez líneas cada una apenas se pase. En la campaña llegó a 4.000 líneas y más de 500 KB, y había que leerla por partes.
- **Recalibrar.** Cada 3 o 4 corridas, contá en el catálogo qué familias dieron bugs en **esta** app y reordená tus prioridades.
- **Reglas a confirmar.** Cuando haya cinco o más preguntas al dueño sin respuesta (sólo las de plata, acceso o datos), listalas en la respuesta final.

## 4. Primera corrida sobre una app nueva: reconocimiento

Hasta 15 minutos, antes de probar nada.

1. Recorré el menú **y cada ficha y cada formulario de edición hasta el último botón**. Marcá los módulos que mueven plata, los que dan o quitan derechos, los que consumen un recurso con tope y **lo que se comparte entre clientes** (servidores, dispositivos, catálogos globales, configuraciones comunes).
2. Para cada módulo, listá las acciones que se pueden deshacer (anular, cancelar, dar de baja, reactivar, reanudar, devolver) y las que no.
3. **Armá la tabla de dependencias**, que es el mapa de la raíz A. Para cada registro que exige algo al crearse, listá todas las acciones que pueden quitar esa condición después. Ejemplos:
   - una reserva exige plan vigente y lugar;
   - un pedido exige stock;
   - un acceso exige permiso.

   Las acciones que quitan la condición incluyen las ediciones genéricas, las masivas y las que hace otro rol. Cada par (dependiente, acción que quita) es una prueba en secuencia y otra en carrera.
4. Buscá los caminos alternativos de entrada de datos: importación, acciones masivas, API, integraciones.
5. Copiá el texto de reglas que muestra la app: pantallas de configuración, vistas previas, diálogos de confirmación, mensajes de rechazo. **Ese texto es la especificación.** Lo que no esté escrito va marcado como supuesto.
6. Registrá qué pedidos hace la pantalla (sección 8) para conocer las rutas de lectura.
7. Elegí con el usuario, o proponé, los **flujos críticos fijos**: de 3 a 6 comprobaciones que se repiten en cada corrida. Plantilla:
   - El tablero o resumen coincide con el recálculo desde los registros.
   - Invariante de saldo: inicial + entradas − salidas = final.
   - Hacer y deshacer la operación principal (cobrar y anular, pedir y cancelar) deja el registro idéntico.
   - La regla de acceso o permiso rechaza a quien debe y acepta a quien corresponde, en sus bordes.
   - Reimportar lo mismo no duplica nada.
8. Sembrá datos inventados con historia: registros vigentes, por vencer, vencidos, impagos y futuros, y **un usuario con dos fuentes del mismo derecho** (raíz C). Usá nombres que digan qué prueban ("Vale Vence Hoy") y un prefijo propio de la corrida.

## 5. Cada corrida, en orden

### 5.1 Preparar

- **Sesión primero.** Antes de leer nada largo, abrí la app y comprobá la sesión con una ruta de lectura. Si pide login, anotá "sin sesión" en la bitácora y **avisale al usuario en el acto** por la vía que llegue (notificación, si es una tarea programada). En la campaña se perdieron seis corridas seguidas sin sesión antes de que el usuario se enterara.
- **Director: dos comprobaciones antes de lanzar al cazador.** (1) Que la app que se sirve sea la versión que se quiere probar: rama, fecha o versión que muestra la pantalla o el despliegue. En una prueba, media corrida se cazó sobre una versión vieja. (2) Si la sesión la abre un gestor de credenciales, probala una vez y mirá la pantalla (el nombre del usuario, una ruta de lectura). Que el gestor diga "sesión iniciada" sólo significa que llenó y envió el formulario, no que la app aceptó. En la misma prueba se perdieron dos intentos porque el usuario guardado en el gestor no era el que se había creado. Si falla, avisá al usuario con la causa probable antes de lanzar a nadie.
- Leé la bitácora (sección 3).
- Hacé el chequeo de configuración (sección 0).
- **Director:** listá todos los issues del repo, abiertos y cerrados, para no duplicar y pasá al lote los "ya conocidos" en palabras de usuario. El cazador los lee ahí; no entra a GitHub.
- **Qué cambió desde la última corrida.** El director lo saca de los issues y PR cerrados desde esa fecha y lo escribe en el lote en palabras de usuario, sin nombres de archivos ni funciones. El cazador lo lee del lote. Para cada arreglo o función nueva, anotá qué caminos nombra y cuáles no. Lo no nombrado es lo primero que se ataca.
- Confirmá el entorno de prueba.
- Elegí las áreas en este orden:
  1. funciones nuevas o arreglos desde la última corrida, con la raíz A y sus caminos hermanos;
  2. pares de la tabla de dependencias (4.3) todavía sin probar, en secuencia y en carrera;
  3. lo que diga "Sin probar todavía".
- Elegí 2 o 3 áreas. En la campaña, las corridas usaron de 6 a 16 minutos de los 45: si terminás antes de los 20 minutos, tomá una más.

### 5.2 Oráculo

- Sacá una **foto** del estado por las rutas de lectura (todos los registros relevantes a CSV) y pasala al script.
- El script es Python: `Decimal` para plata, `dateutil.relativedelta` para fechas, `pandas` con `dtype=str` para que no interprete nada solo. Usá explícito el formato local de la app (separadores de miles y decimales, orden de la fecha).
- **Ejecutalo.** Tiene que terminar sin error y decir cuántas filas leyó contra cuántas esperaba. Sin eso, su resultado no vale.
- El docstring lleva las reglas, con el texto de la app copiado, y los supuestos.
- Una fila ambigua no se adivina: marcala AMBIGUA y calculá los totales para cada interpretación aceptable.
- **Si la app y el oráculo no coinciden, revisá primero el oráculo.** En la campaña, varias diferencias iniciales eran supuestos mal puestos del script.
- Usá **la fecha y la zona horaria que usa el servidor** para "hoy". Si el servidor la informa, leela de ahí. Cerca de la medianoche, la fecha UTC y la local difieren.

### 5.3 Flujos críticos fijos

Recorrelos todos contra el oráculo antes de explorar. No esperes bugs de acá: son la línea de base.

### 5.4 Datos con bordes y relación metamórfica

- Cada carga de datos lleva a propósito: celdas vacías, fila vacía, clave duplicada, campo obligatorio faltante, fecha imposible (31/02, 29/02 de año no bisiesto), fin de mes, cambio de año, número con formato local, espacios, mayúsculas, caracteres no ASCII y una referencia a algo que no existe.
- Al menos una relación metamórfica por corrida:
  - tablero(antes) + efecto del lote = tablero(después);
  - reimportar no duplica;
  - cargar A y B por separado da lo mismo que cargarlas juntas;
  - reordenar filas no cambia totales;
  - aflojar un parámetro de permiso nunca deja afuera a quien antes entraba.

### 5.5 Caza

**Dos tiempos, para que el lote no te sesgue:**

1. **A ciegas.** Con la bitácora, "qué cambió" y las áreas asignadas, recorré el área como usuario, escribí tus propias hipótesis (origen: usuario) y probalas. Al menos un tercio del tiempo de caza. **No abras las hipótesis del lote hasta terminar.**
2. **Con el lote.** Probá las hipótesis del generador (origen: código) en su orden. Cada una termina CONFIRMADA, DESCARTADA o NO SE PUDO PROBAR (con el motivo), anotado en el archivo del lote. Es una sospecha, no un bug: si la app se comporta bien, se descarta sin forzarla.

**Evidencia por paso.** De cada candidato guardá en `evidencia/<corrida>/` una captura o la respuesta del pedido en cada paso que cambia el estado. Sin evidencia guardada no pasa al director.

Aplicá las familias de la sección 6 a las áreas elegidas, empezando por la 1 y la 2. Reglas de trabajo:

- Antes de cada secuencia, sacá foto de **todos** los registros del lote, no sólo del que vas a tocar. Después, diff campo por campo de todos: los bugs aparecen en registros que no eran el objetivo.
- Después de cada paso, leé el estado por la ruta del registro, no por una vista: la pantalla no muestra todo, y una vista filtrada (por ejemplo, sólo activos) puede esconder justo el registro huérfano.
- Un registro nuevo por prueba. Reusar el de un bug anterior ensucia la evidencia.
- **Sembrá el caso cuyo único derecho es el que quitás**, para evitar el falso fantasma (9).
- **Restaurá el estado al terminar cada prueba**, no al final: el navegador puede desconectarse a mitad de corrida.
- Cada hallazgo se anota como **candidato**: pasos numerados desde una sesión nueva, esperado con su regla o cálculo, y obtenido. No abras issues todavía.
- **Antes de llamar bug a una carrera, repetí lo mismo en secuencia.** Si en secuencia da igual, no es carrera: es la regla de la app, u otro bug que se reporta como secuencia.
- Lo cosmético se ignora (2.2).

### 5.6 Verificador

Cada candidato lo repite **otro agente que no vio la caza** (plantilla en 10.1). Lanzalo como subagente nuevo, en primer plano, y esperá a que termine: el navegador se usa de a uno.

- Recibe sólo: pasos, esperado, obtenido, el script del oráculo si es numérico, y los límites de la sección 1. No le cuentes tu hipótesis de causa.
- Recarga la página, crea un registro nuevo, sigue los pasos sin improvisar, vuelve a correr el oráculo, corrige pasos ambiguos y responde "se repite" o "no pude confirmarlo".
- Si es una carrera, decile cuántos intentos hacer (5 a 8) y que mire el estado después de cada uno.
- Al volver, reinstalá tus funciones auxiliares y el envoltorio de `fetch`: la recarga del verificador los borra.
- Sin herramienta para lanzar subagentes: repetilo vos desde una página recién cargada con un registro nuevo, y escribí "verificado por el mismo agente" en el issue y en la bitácora.

### 5.7 Clasificar

Cada hallazgo lleva una clase y una confianza (alta, media o baja):

- bug;
- mala experiencia pero esperada;
- problema de entorno o de datos;
- hueco de prueba;
- no concluyente.

Todo bug que pasa el filtro de 2.2 lleva un **nivel**, uno solo y sin intermedios. Por defecto (la configuración puede cambiarlos): **crítica** (seguridad, datos de otro cliente o persona, plata de terceros), **alta** (plata o datos del negocio mal, acceso o consumo sin derecho, operación bloqueada), **media** (estado inconsistente que el personal nota y corrige a mano). Por debajo de media es observación.

**Sólo "bug crítico (2.2) · alta · repetido por el verificador" se convierte en issue.** El resto va a la bitácora; lo cosmético, como mucho en una línea. Si no hay regla escrita que lo prohíba y puede ser una decisión de diseño, es confianza media: se anota y se le pregunta al dueño.

Excepción: **lo que deja a un cliente afectar a otros o ver sus datos** va como issue aunque no se haya podido ejecutar la acción destructiva. El issue dice qué se vio y qué no se probó. En la campaña quedó primero como observación y el dueño lo corrigió: un botón que deja a cualquier cliente cortar un servicio de todos es crítico.

### 5.8 Issue

El cazador no crea issues: deja cada candidato verificado en `candidatos/` con la plantilla 10.2, más nivel, origen (código o usuario) y ruta de la evidencia. El director lo crea con la etiqueta de nivel y, si la hipótesis venía del código, puede sumar "Dónde mirar" desde la justificación. Sin director, el cazador los crea.

Uno por bug, con la plantilla 10.2. Si varios hallazgos tienen la misma causa visible, van en un solo issue. Mientras un bug de una familia esté abierto, los caminos hermanos que caen en la misma causa se anotan como evidencia en la bitácora. Si el texto del issue o del arreglo no cubre un camino hermano, ese camino sí va como issue aparte. Se crea con la etiqueta `bug` si existe. La API no adjunta imágenes: guardá las capturas y entregáselas al usuario.

Se crean sin pedir confirmación sólo si el usuario nombró el repo en su pedido. Si no, entregá borradores.

### 5.9 Cierre

- Comprobá que se deshizo lo que cambiaste: configuración, precios, reglas. Lo que no tiene deshacer se compensa con el movimiento inverso. Confirmalo leyendo el estado.
- Actualizá la bitácora (sección 3 y plantilla 10.3).
- **Cazador y verificador:** declará en una línea qué archivos abriste fuera de la app. Si tocaste algo del otro lado del muro, la corrida se anota como contaminada.
- **Director:** anotá la fila de ejecución y actualizá el dashboard (13), también si la corrida cortó sin cazar.
- Respondé al usuario según la sección 11.

Cortá al llegar al tope de tiempo o al terminar las áreas elegidas (5.1 dice qué hacer si sobra tiempo). No sigas "hasta que no aparezca nada".

## 6. Familias de prueba

Ordenadas por lo que rindieron en la campaña de origen. Es un punto de partida: recalibrá con la bitácora de cada app (3). Las familias 1 a 9 comparten la raíz: **una acción limpia lo propio y deja sin actualizar lo que depende de ella.**

| # | Familia | Cómo se prueba | En la campaña |
|---|---|---|---|
| 1 | **Revalidar al cambiar el derecho** (raíz A) | Para cada rechazo al *crear* algo ("sin plan", "sin lugar", "sin stock", "sin permiso"), probá cada acción posterior que rompe esa condición, por **todos** los caminos: cancelar, dar de baja al usuario, suspender (individual y masivo), acortar la vigencia, cambiar de plan, editar fechas, deshacer una extensión. Truco: intentá crear el mismo registro de nuevo; si lo rechaza pero el viejo sigue, la incoherencia queda demostrada. | 8 bugs, 3 a 5 minutos cada uno, casi todos por un camino hermano de uno ya arreglado. |
| 2 | **Carrera entre acciones distintas** (raíz A) | `Promise.all` de "crear el dependiente" + "quitar el derecho", con un retraso de 0 a 200 ms delante de una de las dos. 5 a 8 intentos, un registro nuevo cada vez, estado después de cada uno. Una carrera por cada camino de la familia 1. Control en secuencia antes de llamarlo bug. | 2 bugs. |
| 3 | **Deshacer incompleto** (raíz B) | Hacer → deshacer con cada variante que modifique algo además de lo principal: precio editado, descuento, pago parcial, crédito o saldo a favor, dos medios de pago. Diff contra la foto previa. **Compará los dos caminos de deshacer del mismo hecho** (anular contra cancelar o dar de baja). | 2 bugs. |
| 4 | **Ida → usar lo liberado → vuelta** (raíz B) | Mover una fecha o un estado que libera algo, usar lo liberado, volver. La ida y vuelta limpia da diff vacío; el bug aparece al usar en el medio. | 2 bugs. |
| 5 | **Efecto dominó entre módulos** (raíz B) | Antes de deshacer, listá qué creó la acción en *otros* módulos (consumos, asistencias, stock, caja, notificaciones). Después, diff de todos. | 1 bug. |
| 6 | **Cancelación en los tres estados** (raíz B) | Toda cancelación (suspender, cerrar, cancelar en masa) con el recurso pendiente, en curso y terminado. | 1 bug. |
| 7 | **Recurso con tope y varias fuentes** (raíz C) | Usuario con dos derechos sobre lo mismo (dos planes, un plan con tope y otro sin tope, dos packs de créditos). Consumí, cancelá una fuente: ¿a cuál se imputa? Sumá lo consumido entre todas. Repetilo con cada **consumidor nuevo** que agregue una versión. | 3 bugs. |
| 8 | **Ocultar → ocupar → des-ocultar** | Estado reversible que saca un registro de la vista (inactivo, archivado, pausado). Ocultar, que otro ocupe el recurso compartido, des-ocultar, y comparar contra el tope. | 1 bug. |
| 9 | **Marcas guardadas** | Por cada marca que bloquea botones ("Renovado", "Pagado", "Enviado"), prendela y deshacé por *otro camino* (dar de baja el registro hijo en vez de anular). La marca tiene que apagarse. | 1 bug. |
| 10 | **Camino alternativo de entrada** | Cada operación sobre registros nacidos por importación, acción masiva o API. Cada regla de cobro o de permiso en **cada** pantalla que la aplica. | 2 bugs. |
| 11 | **Recurso compartido entre clientes** (raíz D) | En cada pantalla de algo común (servidor, dispositivo, catálogo global), mirá qué ve y qué puede apretar un cliente que no lo usa. No aprietes nada (sección 1). | 1 issue. |
| 12 | **Formato propio que rompe un cálculo** | Sólo en campos de plata, cantidades y fechas: la app tiene que aceptar el formato con que ella misma muestra los datos y no calcular con un valor que rechazó. | 1 bug. |
| 13 | **Conciliar dos registros de la misma entrada** | Para lo que llega por un camino que la prueba no puede disparar (dispositivo, webhook, integración): log crudo ↔ registros que generó, por día y hora exacta. | Aguantó. Detecta pérdidas, duplicados y días corridos. |
| 14 | **Motivo de rechazo verdadero y estado bloqueado** | Cuando la app rechaza con un motivo, comprobá que sea cierto. Cuando un estado bloquea algo, listá *todas* las acciones y anotá cuáles lo respetan. | Evidencia de la familia 9. |
| 15 | **La pantalla no manda** | Pantalla con datos viejos (cambiá el estado por otro lado y actuá sin recargar); total distinto del que calcula el servidor. | Aguantó. Una pasada por app. |
| 16 | **Simultáneos del mismo pedido** | El mismo pedido de 3 a 12 veces a la vez sobre algo con un solo lugar. | Aguantó. Una pasada por app. |
| 17 | **Matriz de configuración** | Si una regla tiene parámetros, 4 o 5 combinaciones en los bordes, comparando *todos* los registros contra el oráculo. Sirve una ruta que evalúe sin registrar. | Aguantó. Una pasada por regla. |
| 18 | **Deshacer raro, bordes de fecha, límites de importe** | Fuera de orden, por renglón, sobre un período cerrado; hoy/ayer/mañana, fin de mes, cambio de año, cerca de medianoche; saldo + 1, cero, negativo, número enorme. | Aguantaron. Aclararon reglas. |

## 7. Seguridad: sólo revisión defensiva

Se mira desde afuera y sin atacar:

- Que las rutas de lectura devuelvan "no autorizado" sin sesión.
- Qué cabeceras de protección manda el sitio (CSP, HSTS, X-Frame-Options, nosniff, Referrer-Policy).
- Si las respuestas traen más datos personales de los que la pantalla necesita.
- **Qué ve y qué puede hacer un cliente sobre lo que comparte con otros** (familia 11): estado y logs de un servicio común, botones que actúan sobre todos, datos o actividad de otros clientes.

No se arman cargas de inyección ni se intenta saltear controles. Permisos entre roles y aislamiento entre cuentas se prueban sólo con una segunda cuenta de prueba que dé el usuario; si no la hay, queda anotado como pendiente. Estos hallazgos van a la bitácora y al resumen. Pasan a issue si el usuario lo pide o si dejan a un cliente afectar a otros o ver sus datos (5.7).

## 8. Técnicas de operación

- **Leer** texto de la página antes que capturas. En apps de una sola página, esperá 3 o 4 segundos después de navegar.
- **Ver qué manda la pantalla**: envolvé `fetch` para registrar método, ruta, cuerpo, estado y respuesta de los pedidos que no son GET. Guardá el original para tus propios pedidos. Una recarga borra el envoltorio y tus funciones auxiliares: reinstalalos. No copies a la bitácora pedidos con tokens de sesión.
- **Rutas de lectura**: salen del registro de red del navegador. No se sacan leyendo los archivos de la app.
- **Cuidar el contexto**: nunca devuelvas en crudo una foto o una matriz grande desde el navegador; en la campaña, 200 a 350 filas costaron de 6 a 25 mil tokens cada vez. Guardala en una variable de la página y devolvé sólo el largo y un total de control. Pasala al sandbox con un script que la extraiga del registro de la sesión por una marca propia, o recortá las columnas a las que usa el oráculo.
- **Repetir en paralelo**: `Promise.all` con N copias del pedido que registraste. Para carreras entre acciones distintas, poné un `setTimeout` de 0 a 200 ms delante de una de ellas para barrer la ventana.
- **Subir un archivo** sin selector nativo: creá un `File` con el contenido, ponelo en el `input` con `DataTransfer` y dispará `change`.
- **Formularios**: tipeá de verdad (clic y teclas). Poner el valor por script no siempre actualiza el estado del framework y el formulario sale vacío. Fechas y desplegables sí suelen llenarse por valor.
- **Diálogos de confirmación nativos**: no dispares el diálogo. Reemplazá `window.confirm` por una función que guarde el texto y acepte, sólo durante ese clic, y restauralo. El texto guardado es especificación.
- **Vistas previas y validaciones que devuelven el valor**: una ruta de "vista previa", o un rechazo que informa el total que calculó el servidor, es un oráculo gratis para probar muchas entradas límite sin ensuciar datos.
- **Fabricar el momento**: si una regla depende de la hora, creá en el entorno de prueba lo necesario para "ahora + 40 minutos" en vez de esperar. Avisale al verificador cuánto tiempo tiene.
- **Sembrar para la regla**: armá a propósito el registro que rompe la hipótesis (dos deudas chicas que juntas pasan el tope; un usuario cuyo único derecho es el que se quita).
- **Hora**: medí el tope con `date -u` del sandbox o con el encabezado `Date` de la API, no a ojo.
- **Desconexiones**: si el navegador deja de responder, esperá y reintentá sólo lecturas. Ante un error a mitad de un script, leé el estado antes de repetir nada.
- **GitHub**: usá REST; en algunos entornos GraphQL (`gh issue ...`) está bloqueado.

## 9. Trampas que parecen bug y no lo son

- **Pantalla sin refrescar.** Tableros y listas pueden mostrar datos viejos hasta navegar a otra sección y volver. Antes de comparar, forzá la recarga.
- **Rangos con extremo exclusivo y bordes de día.** Un filtro "desde hoy hasta hoy" por API puede devolver vacío y estar bien, y una API con fechas sin hora puede cortar en medianoche UTC. Copiá exactamente los bordes que manda la pantalla antes de llamarlo bug.
- **Falso fantasma.** Un registro que "debería haberse cancelado" puede estar justificado por otra fuente. Sembrá un caso cuyo único derecho sea el que quitás.
- **Carrera que no es carrera.** Si en secuencia pasa lo mismo, es la regla (o es otro bug, en secuencia).
- **Conteo redondo.** Exactamente 100 o 50 registros hace sospechar paginación: creá uno más y volvé a contar.
- **El oráculo se equivoca.** Regla supuesta distinta de la real, fila ambigua contada como válida.
- **Sugerencias de mejora y cosméticos.** "Sería mejor que..." no es un bug. Fue la primera causa de falsos positivos medida (38,5% de 52; Su et al., arXiv 2412.08581).
- **Decisiones de diseño.** Si la pantalla tiene un estado pensado para eso (un saldo negativo en rojo), o un aviso que describe el caso, probablemente es intencional: confianza media.

## 10. Plantillas

### 10.1 Encargo al verificador

```
Sos el verificador de un candidato a bug en <URL>, entorno de prueba "<cuenta>".
No viste cómo se encontró. Tu trabajo es repetirlo o decir que no pudiste.

Límites: <copiar los límites fijos de la sección 1>.

Candidato: <una línea>
Pasos:
1. ...
Esperado: <valor y regla>
Obtenido por el cazador: <valor>
Oráculo (si es numérico): <script y cómo correrlo>
Si es una carrera: repetilo hasta <N> veces con un registro nuevo cada vez y mirá
el estado después de cada intento; cortá en el primero que se repita.

Hacé esto:
1. Recargá la página y confirmá que estás en el entorno de prueba.
2. Creá un registro NUEVO equivalente (no uses los del cazador).
3. Seguí los pasos tal como están escritos, sin improvisar.
4. Si es numérico, volvé a correr el oráculo con tus datos.
5. Si un paso es ambiguo, corregilo y decí cómo.
6. Dejá el estado como estaba (lo que no tenga deshacer, compensalo) y decí qué quedó.
Respondé: "se repite" o "no pude confirmarlo", lo que observaste en cada paso,
los datos que creaste y las correcciones a los pasos.
```

### 10.2 Issue

```
Título: <qué se rompe, en palabras del negocio>

## En simple
**Qué pasa:** <una o dos oraciones sin jerga>
**Por qué importa:** <consecuencia para el negocio, con un ejemplo en plata, en personas o en datos>
**Cómo verlo vos:**
1. <un clic o un dato por paso>

## Explicación técnica
- **Qué se observa desde afuera:** <campos, pedidos, respuestas>
- **Regla esperada:** <y de dónde sale: texto de la app o supuesto>
- **Caminos hermanos:** <otras acciones que quitan la misma condición, probadas o no, con su resultado>
- **Hipótesis de causa (sin confirmar, no se miró el código):** <...>

## Reporte formal
- **Clase y confianza:** bug crítico · alta · repetido por <verificador aparte | el mismo agente>
- **Entorno:** <URL, cuenta de prueba, fecha, versión si la pantalla la muestra>
- **Pasos desde una sesión nueva, con datos:** <...>
- **Esperado, con el cálculo que lo da:** <...>
- **Obtenido:** <...>
- **Dato mínimo que lo dispara:** <...>
- **Dónde diverge:** <primer campo o paso distinto>
- **Supuestos del oráculo y lo que no se probó:** <redondeo, formato, reglas inferidas; acciones que no se ejecutaron y por qué>
- **Impacto y severidad sugerida:** <...>

_Encontrado por el agente de pruebas de comportamiento, <fecha>. Usa la app como un usuario y no lee el código._
```

### 10.3 Registro de corrida en la bitácora

```
## Corrida N — AAAA-MM-DD HH:MM
- Sesión y entorno; qué cambió desde la última corrida (issues/PR cerrados):
- Áreas elegidas y por qué:
- Hipótesis de falla probadas (una línea cada una):
- Oráculo: reglas, supuestos, filas leídas contra esperadas, resultado:
- Flujos fijos: resultado de cada uno:
- Bordes en los datos y relación metamórfica usada:
- Pruebas: prueba → esperado → obtenido → aguantó / candidato (también al catálogo):
- Candidatos y veredicto del verificador:
- Clasificación de cada hallazgo:
- Issues creados (número, título, patrón que enseña):
- Observaciones sin issue (sólo plata, acceso o datos):
- Técnicas y reglas nuevas de la app:
- Lo que quedó sin probar:
- Datos sembrados y estados abiertos:
- Pautas no cumplidas y por qué:
```

## 11. Qué decirle al usuario al terminar

Primero el resultado: cuántos bugs críticos confirmados, con el enlace a cada issue y una línea de qué le cuesta al negocio. Después lo que quedó como observación para que decida, sólo lo que toca plata, acceso o datos; lo cosmético no se menciona. Si hay cinco o más reglas a confirmar acumuladas, listalas. Al final lo que no se probó y qué haría falta (una segunda cuenta, un dispositivo de prueba, un permiso de configuración). Sin recuento de pasos. Si la verificación fue del mismo agente, o no se cumplió alguna pauta, decilo.

Si la corrida no pudo operar (sin sesión, sin navegador), avisá en el acto (5.1), no sólo en el registro.

## 12. Generador de hipótesis y muro

El generador lee el código para decirle al cazador **dónde mirar**, sin decirle **qué hay adentro**.

- Leé la bitácora, los issues abiertos y los veredictos del lote anterior. Recorré el código por áreas de riesgo, primero lo que cambió, con las cuatro raíces de 2.1.
- Sólo vale lo que se puede comprobar desde la pantalla, en el entorno de prueba, con los roles que hay. Lo demás (una carrera que pide base propia) va a la justificación como "fuera de caja negra".
- Entregás dos archivos. **El lote** (15.2), de 10 a 15 hipótesis ordenadas por nivel × confianza. **La justificación**, en la carpeta de caja blanca: dónde se ve cada una en el código, versión revisada y áreas no leídas. No se commitea.
- **Prueba de fuga, obligatoria antes de entregar.** Releé el lote buscando rutas de archivos, nombres de funciones, tablas o columnas, identificadores en `camelCase` o `snake_case`, código, números de línea y rutas de API que la pantalla no muestra. Lo que aparezca se reescribe como lo ve un usuario. El director la repite antes de pasar el lote.
- **La falla sospechada se escribe como se ve**, no como se produce: "la deuda queda más baja que antes de cobrar", no "el descuento se suma aunque el pago sea cero".
- **Tres fugas y su cierre:** el cazador llega al código (se lanza sin repo ni carpeta de caja blanca; según `muro`, en un espacio aparte o por instrucción con declaración de cierre); el texto de issues y PR (el cazador no entra a GitHub); la hipótesis misma (los dos tiempos de 5.5).
- **De vuelta sólo cruzan veredictos.** Con ellos el generador calibra su confianza: si lo que marcó "alta" se confirma menos de la mitad de las veces, sobrestima.

## 13. Ejecuciones y dashboard

Toda ejecución, haya cazado o no, deja una fila en la bitácora (15.3). El dashboard sale sólo de esa tabla; si no coinciden, manda la bitácora. Muestra:

- **Panel de configuración:** la configuración común vigente, su último cambio y lo que falta. Credenciales sólo por referencia; nada de `config-director.yaml`.
- **Bugs por día:** barras apiladas en los tres niveles, con la cantidad de corridas del día debajo.
- **Acumulado:** una línea con el total en el tiempo, debajo y con el mismo eje.

Un bug se cuenta el día en que se confirmó, una sola vez; un veredicto posterior de falso no lo resta. Una corrida sin hallazgos suma cero y se anota: **línea plana con corridas es estabilidad; sin corridas, es que nadie cazó.** Marcá el día en que cambió la herramienta o el modelo. Sólo conteos y fechas, nada del texto de los issues.

Es una página privada que cada ejecución actualiza con la serie completa; si no se puede publicar, `dashboard.html` autocontenido en la carpeta de salida. Si falla, no frena la corrida: se anota en la fila.

## 14. Mejora continua del skill

Sólo con señales que vienen de afuera del agente.

**Captura, cada corrida.** En la bitácora: qué funcionó y qué falló del método; toda corrección del usuario con fecha y origen; el veredicto de cada issue según cómo se cerró (válido, falso, o ruido: cierto pero a propósito); los **escapes** (bug real que la caza no vio, lo encuentre quien lo encuentre, y por qué no se vio); y el rendimiento por familia y por origen. Una lección rige desde la corrida siguiente, sin tocar el skill.

**Retro semanal, o a pedido.** El director mide como fracción (precisión, escapes, confirmados por corrida, acierto del generador por confianza), busca errores repetidos y reglas que se contradicen o no se usan, y propone **como máximo 3 cambios** al skill, cada uno con las corridas, veredictos o escapes que lo motivan. Un solo caso es observación hasta que el usuario lo confirme o se repita; un escape alcanza para agregar una prueba.

**Qué espera el sí del usuario.** Agregar una prueba o una trampa se activa solo. Dejar de mirar algo, bajar un nivel o sacar una familia espera, porque mal aprendido esconde bugs. Nada toca los límites de la sección 1, el oráculo ni el muro.

**Evaluación y entrega.** Probá cada cambio con casos que no necesitan la app (prueba de fuga sobre un lote con fugas plantadas, encargo al verificador sin causa, nivel de issues ya cerrados). Son ediciones puntuales, no reescrituras. Al skill sube sólo método; lo propio de la app queda en la bitácora. El agente propone (por la vía que tenga la herramienta, o un PR si el skill vive en un repo) y el usuario aprueba; mientras tanto queda en la parte 12 de la bitácora. Cada versión suma una línea al historial; si los números empeoran, la retro siguiente propone deshacerla.

## 15. Plantillas de la versión 2

**15.1 Campos de configuración** (YAML; (o) = obligatorio). `config.yaml`: `app.nombre` (o), `app.url` (o), `app.otras_urls`, `entorno_prueba.cuenta` (o), `entorno_prueba.como_confirmarlo` (o), `roles_de_prueba`, `credenciales` (nombre + dónde vive), `carpetas.base` (o), `carpetas.salida_local`, `ejecucion.corridas_por_dia`, `ejecucion.horarios`, `ejecucion.tope_minutos`, `ejecucion.por_rol.<rol>` (herramienta, modelo, ajustes), `ejecucion.capacidades`, `niveles`, `muro` (`espacio_aparte` o `por_instruccion`), `dashboard`, `retro`, `extra`. `config-director.yaml`: `repo` (o), `rama`, `etiquetas`, `carpeta_justificacion` (o), `extra`. Cada campo lleva al lado un comentario con qué es y qué rol lo usa.

**15.2 Lote de hipótesis**

```
# <app>: hipótesis para probar como caja negra — Lote N, <fecha>
## Reglas para quien prueba
## Qué cambió (en palabras de usuario)
## Ya conocidos (no reportar)
## Resumen
| Id | Área | Hipótesis | Nivel | Confianza | Origen | Veredicto |
## Hnn. <título en palabras del negocio>
- Área · Rol · Nivel / confianza · Origen: <código | usuario>
- Contexto · Preparar · Pasos · Resultado correcto · Falla sospechada y cómo se ve
- Veredicto: <...> · fecha · corrida · evidencia
```

Las del cazador van al mismo archivo, numeradas Unn.

**15.3 Fila de ejecución**

```
| # | fecha | programada/manual | caza/sin hallazgos/bloqueada/retro | herramienta · modelo | crítica | alta | media | acumulado | nota |
```

**15.4 Lección**

```
- L<nn> · <fecha> · origen: <veredicto de #issue | escape | corrección del usuario | retro>
  Qué pasó · Regla · Para qué rol · Estado: <observación | activa | espera ok | en el skill v… | retirada>
```

## 16. Seguimiento de issues cerrados

Un issue cerrado no es un bug arreglado hasta que se lo vuelve a probar. Al empezar cada corrida, antes de la fase 1:

1. El director lista los issues que abrió este skill y que se cerraron desde la última revisión (bitácora, parte 5: cada bug lleva su estado). Al cazador le pasa sólo el número y los pasos del issue, nunca el pull request ni el commit que lo cerró.
2. El cazador repite los pasos desde cero en el entorno de prueba, con datos nuevos, y prueba además una variante cercana. Hasta 3 issues y 10 minutos por corrida; el resto queda en cola, primero los de nivel más alto.
3. Veredicto, anotado en la parte 5 con fecha y corrida:
   - **verificado**: ya no falla. El director lo comenta en el issue.
   - **sigue fallando**: la primera vez, el director comenta la evidencia y pregunta si el arreglo está desplegado; queda "a reverificar". Si falla otra vez en una corrida posterior, lo reabre con la evidencia.
   - **no se pudo reverificar**: se anota por qué y queda en cola.
4. La fila de ejecución lo lleva en la nota: `reverificados: #n ok, #m reabierto`. Un reabierto no suma como bug nuevo, pero es un escape del arreglo y va a la parte 11.

Los cerrados como "no es un bug" o duplicado no se reverifican: se anotan como veredicto para la mejora continua (14).

## Historial de versiones

| Versión | Fecha | Qué cambió |
|---|---|---|
| 1 | dic 2026 | Método de caza de caja negra, tras 38 corridas |
| 2 | 2026-12-18 | Roles y muro, configuración, generador, niveles, dashboard, mejora continua |
| 2.1 | 2026-12-18 | Seguimiento de issues cerrados y reverificación (16) |
| 2.2 | 2026-12-18 | Cazador sólo con navegador y guía de onboarding |
| 2.3.0 | 2026-12-18 | Plugin de Claude Code; adaptador de Claude aparte |
| 2.3.1 | 2026-12-18 | Antes de lanzar: versión servida y login del gestor comprobados por el director (5.1) |
