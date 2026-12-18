# Adaptador: Claude

Cómo se cubre cada capacidad que pide el skill cuando corre en Claude (Claude Code, la app de escritorio o un hilo de proyecto de claude.ai). Con otra herramienta este archivo no hace falta: usá su equivalente.

| Capacidad | En Claude |
|---|---|
| Navegador del cazador | El navegador integrado de la app de escritorio (herramientas `Claude_Browser`). Preparalo con `docs/onboarding-navegador.md`. |
| Cazador con sólo navegador | El agente `bughunt-web:bughunt-cazador`, que trae el plugin (`agents/bughunt-cazador.md` en el repo del skill). Su campo `tools` es la lista cerrada. |
| Agente nuevo que no vio lo anterior (verificador) | Lanzar otra vez `bughunt-web:bughunt-cazador` como subagente nuevo, en primer plano, sólo con pasos, esperado y obtenido. |
| Listar issues para no duplicar | `gh api 'repos/DUEÑO/REPO/issues?state=all&per_page=100'`, página por página (`&page=N`). |
| Crear un issue | `gh api repos/DUEÑO/REPO/issues --method POST --input issue.json`, con la etiqueta `bug` si existe. |
| Comentar o reabrir un issue | `gh api repos/DUEÑO/REPO/issues/N/comments --method POST -f body=...` y `gh api repos/DUEÑO/REPO/issues/N --method PATCH -f state=open`. |
| Publicar el dashboard | Un artefacto de tipo Data con dos conjuntos de datos de archivo (`ejecuciones` y `config`) y `dashboard/pagina_dashboard.html` como página. En cada corrida se suben los CSV nuevos y se actualiza la dirección de cada conjunto. |
| Correr solo | Una tarea programada con `plantillas/encargo-tarea-programada.md` como encargo. |

## Notas del plugin

- Un agente con el mismo nombre en `.claude/agents/` del proyecto o en `~/.claude/agents/` le gana al del plugin. Si quedó una copia de una versión anterior, borrala.
- Claude Code ignora en los agentes de un plugin los campos `hooks`, `mcpServers` y `permissionMode`. El cazador no los usa: su muro es la lista de `tools`.
- Las sesiones en la nube de claude.ai no leen los marketplaces del `.claude/settings.json` del repo. Ahí el plugin se habilita desde la cuenta de claude.ai (ver el README del repo del skill).
