import os
import subprocess

out_dir = "/home/emers/Universidad/lineas-de-transmision/entregables/tareas/topografia-rutas/plano-17"
os.makedirs(out_dir, exist_ok=True)

html_path = os.path.join(out_dir, "plano_17_topografia.xls")
ods_path = os.path.join(out_dir, "plano_17_topografia.ods")

# Definición de datos extraídos del Plano 17 (Levantamiento Topográfico, ENATREL - Nicaragua)
# Columnas:
# (Punto, Cota [m], Distancia Parcial [m], Progresiva Formato, Progresiva Numérica [m], Dueño, Tipo de Suelo)

data = [
    ("Inicio Tramo", "-", "-", "24+000.000", 24000.000, "-", "-"),
    ("POT-401", 674.640, 79.766, "24+079.766", 24079.766, "-", "TACOTALES"),
    ("POT-402", 676.240, 38.421, "24+118.187", 24118.187, "-", "TACOTALES"),
    ("POT-403", 677.260, 36.665, "24+154.852", 24154.852, "-", "TACOTALES"),
    ("POT-404", 677.690, 80.851, "24+235.703", 24235.703, "-", "TACOTALES"),
    ("POT-405", 681.020, 78.039, "24+313.742", 24313.742, "FELIX SUAREZ", "TACOTALES"),
    ("POT-406", 686.520, 56.048, "24+369.790", 24369.790, "FELIX SUAREZ", "TACOTALES"),
    ("POT-407", 689.710, 75.183, "24+444.973", 24444.973, "-", "TACOTALES"),
    ("POT-408", 687.030, 61.186, "24+506.159", 24506.159, "MARIA DEL CARMEN GOMEZ", "TACOTALES"),
    ("POT-409", 686.400, 51.646, "24+557.805", 24557.805, "MARIA DEL CARMEN GOMEZ", "TACOTALES"),
    ("POT-410", 688.270, 33.436, "24+591.241", 24591.241, "MARIA DEL CARMEN GOMEZ", "TACOTALES"),
    ("POT-411", 693.280, 19.105, "24+610.346", 24610.346, "MARIA DEL CARMEN GOMEZ", "TACOTALES"),
    ("PI-14", 707.180, 88.397, "24+698.743", 24698.743, "-", "TACOTALES"),
    ("POT-412", 704.400, 52.052, "24+750.795", 24750.795, "-", "TACOTALES"),
    ("POT-413", 710.840, 46.199, "24+796.994", 24796.994, "-", "TACOTALES"),
    ("POT-414", 710.810, 37.793, "24+834.787", 24834.787, "-", "TACOTALES"),
    ("POT-415", 706.450, 33.512, "24+868.299", 24868.299, "-", "TACOTALES"),
    ("POT-416", 732.310, 52.451, "24+920.750", 24920.750, "-", "TACOTALES"),
    ("POT-417", 737.970, 24.902, "24+945.652", 24945.652, "-", "TACOTALES"),
    ("POT-418", 738.100, 19.026, "24+964.678", 24964.678, "-", "TACOTALES"),
    ("POT-419", 733.400, 28.422, "24+993.100", 24993.100, "-", "TACOTALES"),
    ("POT-420", 727.570, 29.321, "25+022.421", 25022.421, "-", "TACOTALES"),
    ("POT-421", 735.380, 30.943, "25+053.364", 25053.364, "-", "TACOTALES"),
    ("POT-422", 741.000, 46.092, "25+099.456", 25099.456, "-", "TACOTALES"),
    ("POT-423", 735.700, 46.889, "25+146.345", 25146.345, "TOMAS GOMEZ", "TACOTALES"),
    ("POT-424", 736.670, 33.259, "25+179.604", 25179.604, "TOMAS GOMEZ", "TACOTALES"),
    ("POT-425", 732.820, 31.890, "25+211.494", 25211.494, "TOMAS GOMEZ", "TACOTALES"),
    ("POT-426", 722.470, 35.606, "25+247.100", 25247.100, "TOMAS GOMEZ", "TACOTALES"),
    ("POT-427", 707.690, 36.957, "25+284.057", 25284.057, "TOMAS GOMEZ", "TACOTALES"),
    ("POT-428", 696.780, 30.148, "25+314.205", 25314.205, "TOMAS GOMEZ", "TACOTALES"),
    ("POT-429", 707.670, 28.006, "25+342.211", 25342.211, "-", "TACOTALES"),
    ("POT-430", 728.730, 91.566, "25+433.777", 25433.777, "-", "TACOTALES"),
    ("POT-431", 719.500, 40.585, "25+474.362", 25474.362, "-", "TACOTALES")
]

rows_html = []
for idx, (pto, cota, d_par, prog_str, prog_num, dueno, suelo) in enumerate(data, start=1):
    bg_class = "bg-accent" if idx % 2 == 0 else ""
    cota_str = f"{cota:.3f}" if isinstance(cota, (int, float)) else str(cota)
    d_par_str = f"{d_par:.3f}" if isinstance(d_par, (int, float)) else str(d_par)
    prog_num_str = f"{prog_num:.3f}" if isinstance(prog_num, (int, float)) else str(prog_num)
    
    rows_html.append(f"""    <tr class="{bg_class}">
        <td class="text-center">{idx}</td>
        <td class="text-center font-bold">{pto}</td>
        <td class="text-right">{cota_str}</td>
        <td class="text-right">{d_par_str}</td>
        <td class="text-center font-bold">{prog_str}</td>
        <td class="text-right">{prog_num_str}</td>
        <td class="text-left">{dueno}</td>
        <td class="text-center">{suelo}</td>
    </tr>""")

rows_joined = "\n".join(rows_html)

html_content = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
    body {{ font-family: 'Segoe UI', Arial, sans-serif; background-color: #ffffff; margin: 20px; }}
    h1 {{ color: #1F4E79; font-size: 16pt; margin-bottom: 4px; }}
    h2 {{ color: #2E75B6; font-size: 11pt; margin-top: 5px; margin-bottom: 12px; font-weight: normal; }}
    .project-info {{ margin-bottom: 15px; font-size: 9.5pt; color: #333333; }}
    table {{ border-collapse: collapse; margin-bottom: 20px; font-size: 9.5pt; width: 100%; }}
    th {{ background-color: #1F4E79; color: #ffffff; font-weight: bold; border: 1px solid #A6A6A6; padding: 6px 8px; text-align: center; }}
    td {{ border: 1px solid #D9D9D9; padding: 5px 8px; }}
    .text-left {{ text-align: left; }}
    .text-center {{ text-align: center; }}
    .text-right {{ text-align: right; }}
    .font-bold {{ font-weight: bold; }}
    .bg-accent {{ background-color: #F2F5F9; }}
    .summary-box {{ margin-top: 15px; padding: 10px; background-color: #F8F9FA; border-left: 4px solid #1F4E79; font-size: 9pt; }}
</style>
</head>
<body>

<h1>LEVANTAMIENTO TOPOGRÁFICO — PLANO 17</h1>
<h2>Línea de Transmisión Eléctrica | Subestación Ocotal (24+000 a 25+500)</h2>

<div class="project-info">
    <strong>Proyecto:</strong> Levantamiento Topográfico Altimetría y Planimetría<br>
    <strong>Tramo:</strong> 24+000 a 25+500 | <strong>Plano:</strong> 17 | <strong>Escala Horiz:</strong> 1:2000 | <strong>Escala Vert:</strong> 1:500
</div>

<table>
    <thead>
        <tr>
            <th>N°</th>
            <th>PUNTO</th>
            <th>COTA DEL TERRENO (m)</th>
            <th>DISTANCIA PARCIAL (m)</th>
            <th>DISTANCIA PROGRESIVA</th>
            <th>PROGRESIVA ACUMULADA (m)</th>
            <th>DUEÑO</th>
            <th>TERRENO (TIPO DE SUELO)</th>
        </tr>
    </thead>
    <tbody>
{rows_joined}
    </tbody>
</table>

<div class="summary-box">
    <strong>Resumen del Levantamiento del Tramo:</strong><br>
    • Longitud total del tramo relevado: <strong>474.362 m</strong> (desde 24+000.000 hasta 25+474.362).<br>
    • Cota mínima: <strong>674.640 m</strong> (POT-401).<br>
    • Cota máxima: <strong>741.000 m</strong> (POT-422).<br>
    • Desnivel máximo en el tramo (&Delta;h): <strong>66.360 m</strong>.<br>
    • Vértice de deflexión horizontal: <strong>PI-14</strong> (Deflexión Derecho, progresiva 24+698.743, Cota 707.180 m).
</div>

</body>
</html>
"""

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"HTML intermedio escrito en: {html_path}")

cmd = ["libreoffice", "--headless", "--convert-to", "ods", "--outdir", out_dir, html_path]
res = subprocess.run(cmd, capture_output=True, text=True)
if res.returncode == 0:
    print(f"Archivo ODS generado con éxito en: {ods_path}")
else:
    print("Error generando ODS:")
    print(res.stderr)
