#!/usr/bin/env python3
"""Saca de la carpeta de estado los dos archivos de datos del dashboard.

Uso:  python3 datos_dashboard.py <carpeta base> <carpeta de salida>

Lee  <base>/bitacora.md  (parte "## 10. Ejecuciones", una fila por ejecución)
     <base>/config.yaml  (configuración común; nunca la del director)
Escribe  ejecuciones.csv  una fila por DÍA: fecha, corridas, critica, alta, media, total, acumulado, herramienta
         config.csv       una fila por campo: campo, valor, estado (ok | falta | provisional)

Reglas (skill bughunt-web v2, sección 13): una ejecución sin hallazgos suma cero y cuenta como
corrida; las filas de origen "histórico" no dicen cuántas corridas hubo, así que el día queda
con corridas vacío; el acumulado se recalcula acá y no se copia de la bitácora.
"""
import csv, re, sys, collections, pathlib

base, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)

texto = (base / "bitacora.md").read_text(encoding="utf-8")
m = re.search(r"^## 10\. Ejecuciones\s*$(.*?)(?=^## |\Z)", texto, re.S | re.M)
if not m:
    sys.exit("No encontré la parte '## 10. Ejecuciones' en bitacora.md")
dias = collections.OrderedDict()
leidas = 0
for linea in m.group(1).splitlines():
    c = [x.strip() for x in linea.strip().strip("|").split("|")]
    if len(c) < 9 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c[1]):
        continue
    leidas += 1
    d = dias.setdefault(c[1], dict(corridas=0, sin_dato=False, critica=0, alta=0, media=0, herr=[]))
    if c[2].lower().startswith("hist"):
        d["sin_dato"] = True
    else:
        d["corridas"] += 1
    for k, i in (("critica", 5), ("alta", 6), ("media", 7)):
        d[k] += int(c[i] or 0)
    if c[4] and c[4] != "sin dato" and c[4] not in d["herr"]:
        d["herr"].append(c[4])
acum = 0
with open(out / "ejecuciones.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["fecha", "corridas", "critica", "alta", "media", "total", "acumulado", "herramienta"])
    for fecha in sorted(dias):
        d = dias[fecha]
        total = d["critica"] + d["alta"] + d["media"]
        acum += total
        corridas = "" if (d["sin_dato"] and d["corridas"] == 0) else d["corridas"]
        w.writerow([fecha, corridas, d["critica"], d["alta"], d["media"], total, acum, " / ".join(d["herr"])])

cfg = (base / "config.yaml").read_text(encoding="utf-8")
def valor(patron):
    mm = re.search(patron, cfg, re.M)
    if not mm:
        return ""
    return re.sub(r"(^|\s+)#.*$", "", mm.group(1)).strip().replace('"', "").strip("[]")
campos = [
    ("App", valor(r"^\s+nombre:\s*(.*)$")),
    ("Dirección", valor(r"^\s+url:\s*(.*)$")),
    ("Entorno de prueba", valor(r"^\s+cuenta:\s*(.*)$")),
    ("App de socios", valor(r"^\s+app_de_socios:\s*(.*)$")),
    ("Segundo gimnasio de prueba", valor(r"^\s+segundo_gimnasio:\s*(.*)$")),
    ("Corridas por día", valor(r"^\s+corridas_por_dia:\s*(.*)$")),
    ("Horarios", valor(r"^\s+horarios:\s*(.*)$")),
    ("Tope por corrida (min)", valor(r"^\s+tope_minutos:\s*(.*)$")),
    ("Cazador", valor(r"^\s+cazador:\s*\{herramienta:\s*([^,}]*)")),
    ("Modelo del cazador", valor(r"^\s+cazador:\s*\{[^}]*modelo:\s*([^,}]*)")),
    ("Niveles", valor(r"^niveles:\s*(.*)$")),
    ("Muro", valor(r"^muro:\s*(.*)$")),
    ("Retro", valor(r"^retro:\s*(.*)$")),
    ("Credenciales", "por referencia: " + ", ".join(re.findall(r"^\s+- nombre:\s*(\S+)\s*\n\s+donde_vive:", cfg, re.M))),
]
provisional = {"Niveles", "Muro"} if "provisional" in cfg else set()
with open(out / "config.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["campo", "valor", "estado"])
    for k, v in campos:
        estado = "falta" if not v else ("provisional" if k in provisional and re.search(rf"^{'niveles' if k=='Niveles' else 'muro'}:.*provisional", cfg, re.M) else "ok")
        w.writerow([k, v or "sin definir", estado])
print(f"Filas de ejecución leídas: {leidas} · días: {len(dias)} · acumulado: {acum}")
