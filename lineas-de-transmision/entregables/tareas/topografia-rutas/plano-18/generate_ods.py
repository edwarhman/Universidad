import os
import subprocess

out_dir = "/home/emers/Universidad/lineas-de-transmision/entregables/tareas/topografia-rutas/plano-18"
os.makedirs(out_dir, exist_ok=True)

html_path = os.path.join(out_dir, "plano_18_topografia.xls")
ods_path = os.path.join(out_dir, "plano_18_topografia.ods")

# Definición de datos extraídos del Plano 18 (Levantamiento Topográfico, ENATREL - Nicaragua)
# Columnas:
# (Punto, Cota [m], Distancia Parcial [m], Progresiva Formato, Progresiva Numérica [m], Dueño, Tipo de Suelo)

data = [
    ("Inicio Tramo", "-", "-", "25+500.000", 25500.000, "-", "-"),
    ("POT-432", 703.350, 120.862, "25+595.224", 25595.224, "CARLOS BLANDINO", "POTREROS"),
    ("PI-15", 742.910, 77.519, "25+672.743", 25672.743, "CARLOS BLANDINO", "POTREROS"),
    ("POT-433", 731.520, 61.307, "25+734.050", 25734.050, "CARLOS BLANDINO", "POTREROS"),
    ("POT-434", 714.650, 65.154, "25+799.204", 25799.204, "-", "POTREROS"),
    ("POT-435", 725.750, 108.929, "25+908.133", 25908.133, "-", "POTREROS"),
    ("PI-16", 727.330, 75.403, "25+983.536", 25983.536, "-", "PASTIZALES"),
    ("POT-436", 727.620, 11.788, "25+995.324", 25995.324, "-", "PASTIZALES"),
    ("POT-437", 717.730, 48.897, "26+044.221", 26044.221, "-", "PASTIZALES"),
    ("POT-438", 702.440, 48.121, "26+092.342", 26092.342, "-", "PASTIZALES"),
    ("POT-439", 719.150, 83.747, "26+176.089", 26176.089, "CARLOS BLANDINO", "TACOTALES"),
    ("POT-440", 741.740, 111.715, "26+287.804", 26287.804, "CARLOS BLANDINO", "TACOTALES"),
    ("POT-441", 738.400, 10.050, "26+297.854", 26297.854, "-", "TACOTALES"),
    ("POT-442", 714.160, 45.011, "26+342.865", 26342.865, "-", "TACOTALES"),
    ("POT-443", 707.730, 26.370, "26+369.235", 26369.235, "-", "TACOTALES"),
    ("POT-444", 713.360, 40.650, "26+409.885", 26409.885, "-", "TACOTALES"),
    ("POT-445", 709.120, 29.017, "26+438.902", 26438.902, "-", "TACOTALES"),
    ("POT-446", 703.620, 83.507, "26+522.409", 26522.409, "-", "POTREROS"),
    ("POT-447", 711.680, 37.833, "26+560.242", 26560.242, "-", "POTREROS"),
    ("POT-448", 696.640, 41.578, "26+601.820", 26601.820, "-", "PASTIZALES"),
    ("POT-449", 719.740, 126.817, "26+728.637", 26728.637, "NORLAN BELTRAN", "PASTIZALES"),
    ("POT-450", 700.810, 57.918, "26+786.555", 26786.555, "-", "PASTIZALES"),
    ("POT-451", 698.470, 51.217, "26+837.772", 26837.772, "-", "PASTIZALES"),
    ("POT-452", 718.500, 87.041, "26+924.813", 26924.813, "-", "PASTIZALES")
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

<h1>LEVANTAMIENTO TOPOGRÁFICO — PLANO 18</h1>
<h2>Línea de Transmisión Eléctrica | Subestación Ocotal (25+500 a 27+000)</h2>

<div class="project-info">
    <strong>Proyecto:</strong> Levantamiento Topográfico Altimetría y Planimetría<br>
    <strong>Tramo:</strong> 25+500 a 27+000 | <strong>Plano:</strong> 18 | <strong>Escala Horiz:</strong> 1:2000 | <strong>Escala Vert:</strong> 1:500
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
    • Longitud del tramo relevado en este plano: <strong>1424.813 m</strong> (desde 25+500.000 hasta 26+924.813).<br>
    • Cota mínima: <strong>696.640 m</strong> (POT-448).<br>
    • Cota máxima: <strong>742.910 m</strong> (PI-15).<br>
    • Desnivel máximo en el tramo (&Delta;h): <strong>46.270 m</strong>.<br>
    • Vértices de deflexión horizontal: <strong>PI-15</strong> (progresiva 25+672.743, Cota 742.910 m) y <strong>PI-16</strong> (progresiva 25+983.536, Cota 727.330 m).<br>
    • Dueños del derecho de vía identificados: Carlos Blandino, Norlan Beltrán.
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
