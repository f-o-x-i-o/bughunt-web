# Mejora continua del skill

El skill se corrige con evidencia que viene de afuera del agente. Este documento da los formatos; la regla está en la sección 14 del skill.

## El ciclo

1. **Captura, en cada corrida.** Se anota en la bitácora, parte 11.
2. **Retro semanal, o a pedido.** El director mide, busca patrones y propone como máximo 3 cambios.
3. **Aprobación.** Una persona dice sí o no a cada cambio. Nada cambia sin su sí.
4. **Entrega.** Cambios chicos y puntuales al `SKILL.md`, con una línea nueva en el historial de versiones. En este repo, por pull request. Para que la versión nueva le llegue a quien usa el plugin, el mismo PR sube `version` en `.claude-plugin/plugin.json` y agrega su línea en `CHANGELOG.md`; al mergear se crea el tag `vX.Y.Z`.
5. **Control.** Si los números empeoran, la retro siguiente propone deshacer el cambio.

## Qué se captura (bitácora, parte 11)

Lecciones, una por renglón:

```
- L<nn> · <fecha> · origen: <veredicto de #issue | escape | corrección del usuario | retro>
  Qué pasó · Regla · Para qué rol · Estado: <observación | activa | espera ok | en el skill v… | retirada>
```

Veredictos de los issues, según cómo se cerraron:

```
| issue | nivel | origen (código/usuario) | familia | cierre: válido / falso / ruido | reverificado |
```

Escapes, que son bugs reales que la caza no vio:

```
- E<nn> · <fecha> · quién lo encontró · por qué la caza no lo vio · qué prueba lo habría visto
```

## Qué mide la retro

- Precisión: issues válidos sobre issues creados.
- Escapes por semana.
- Bugs confirmados por corrida.
- Acierto del generador: hipótesis confirmadas sobre probadas, por nivel de confianza.
- Arreglos que no aguantaron: issues reabiertos al reverificar.

## Reglas de la propuesta

- Máximo 3 cambios por ciclo.
- Cada cambio cita las corridas, veredictos o escapes que lo motivan.
- Un solo caso es una observación hasta que se repita o la persona lo confirme. Un escape alcanza para agregar una prueba.
- Agregar una prueba o una trampa se activa solo. Dejar de mirar algo, bajar un nivel o sacar una familia espera el sí.
- Nada toca los límites de la sección 1, el oráculo ni el muro.
- Al skill sube sólo método. Lo propio de cada app queda en su bitácora.

## Formato de la propuesta

```
## Retro <fecha> — período <desde> a <hasta>
Números: precisión x/y · escapes n · confirmados por corrida n · acierto del generador x/y
Cambio 1: <qué texto cambia> · Evidencia: <corridas, issues, escapes> · Riesgo · Espera sí: <sí/no>
Cambio 2: ...
Cambio 3: ...
Descartado esta vez: <observaciones que todavía no alcanzan>
```

## Probar un cambio sin la app

- Prueba de fuga: pasarle al generador un lote con fugas plantadas y ver que las encuentra.
- Encargo al verificador: darle pasos sin la causa y ver que no la inventa.
- Niveles: volver a clasificar issues ya cerrados y comparar con el nivel que tuvieron.
