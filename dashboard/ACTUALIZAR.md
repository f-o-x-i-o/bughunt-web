# Cómo actualizar el dashboard después de una corrida

1. Agregá la fila de la corrida en la parte "10. Ejecuciones" de `bitacora.md` (plantilla 15.3 del skill).
2. Generá los datos: `python3 dashboard/datos_dashboard.py <carpeta de estado> <carpeta de salida>`. Salen `ejecuciones.csv` (una fila por día: corridas, bugs por nivel, total y acumulado) y `config.csv` (campos de la configuración con su estado: ok, falta o provisional).
3. Publicá los dos CSV donde viva tu dashboard y anotá su dirección en el campo `dashboard` de `config.yaml`.

Con Claude: un artefacto de tipo Data con dos conjuntos de datos de archivo (`ejecuciones` y `config`) y `pagina_dashboard.html` como página. En cada corrida se suben los CSV nuevos y se actualiza la dirección de cada conjunto.

Con otra herramienta: cualquier gráfico sobre `ejecuciones.csv` sirve. Barras apiladas por día en los tres niveles, y debajo una línea con el acumulado.

Si la herramienta que corre no puede publicar, dejá los CSV en la carpeta de estado y avisá en el resumen de la corrida.
