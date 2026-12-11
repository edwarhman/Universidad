# Implementación de Feature 14: Culminación del Informe 6 (informe_6)

## Información General
- **Proyecto:** `maquinas-electricas-i`
- **Feature ID:** 14
- **Nombre:** `informe_6`
- **Título:** Informe 6 — Transformador Monofásico. Rendimiento
- **Tipo:** `informe`
- **Estado alcanzado:** `in_progress` (listo para verificación y paso a revisión)

## Resumen del Trabajo Realizado

Se completaron e implementaron íntegramente las secciones experimentales, de análisis y de conclusiones en el documento principal del **Informe N°6: Transformador Monofásico. Rendimiento** (`maquinas-electricas-i/entregables/informes/Informe6/`), incorporando la totalidad de los datos experimentales provistos por el usuario correspondientes a la sesión de laboratorio.

### 1. Sección de Resultados (`texto/resultados.tex`)
- **Parámetros nominales de placa:**
  - $S_n = 1000\text{ VA}$, $110 - 120\text{ V} / 220 - 240\text{ V}$, $I_{n,\text{BT}} = 5\text{ A}$, $I_{n,\text{AT}} = 5\text{ A}$, $f = 60\text{ Hz}$, $T_{\text{amb}} = 27{,}0 \pm 0{,}5~^{\circ}\mathrm{C}$.
- **Mediciones de resistencia de devanados en frío (CC):**
  - Baja tensión (110 V / Entrada): $V$ vs. $I$ con cálculo de $R = V/I$ y propagación de incertidumbre $\Delta R = R\sqrt{(\Delta V/V)^2 + (\Delta I/I)^2}$.
    - Puntos: $(0{,}16 \pm 0{,}02\text{ V}, 1{,}0 \pm 0{,}1\text{ A}) \rightarrow R = 0{,}160 \pm 0{,}026\,\Omega$; $(0{,}14\text{ V}, 0{,}8\text{ A}) \rightarrow R = 0{,}175 \pm 0{,}033\,\Omega$; $(0{,}10\text{ V}, 0{,}6\text{ A}) \rightarrow R = 0{,}167 \pm 0{,}043\,\Omega$; $(0{,}08\text{ V}, 0{,}3\text{ A}) \rightarrow R = 0{,}267 \pm 0{,}111\,\Omega$.
    - Resistencia media en frío BT: $\overline{R}_{\text{BT},f} = 0{,}192 \pm 0{,}032\,\Omega$; valor nominal a 1 A: $0{,}160\,\Omega$.
  - Alta tensión (220 V / Salida):
    - Puntos: $(0{,}64\text{ V}, 1{,}0\text{ A}) \rightarrow R = 0{,}640 \pm 0{,}067\,\Omega$; $(0{,}50\text{ V}, 0{,}8\text{ A}) \rightarrow R = 0{,}625 \pm 0{,}082\,\Omega$; $(0{,}40\text{ V}, 0{,}6\text{ A}) \rightarrow R = 0{,}667 \pm 0{,}116\,\Omega$; $(0{,}30\text{ V}, 0{,}4\text{ A}) \rightarrow R = 0{,}750 \pm 0{,}194\,\Omega$.
    - Resistencia media en frío AT: $\overline{R}_{\text{AT},f} = 0{,}670 \pm 0{,}062\,\Omega$; valor nominal a 1 A: $0{,}640\,\Omega$.
- **Mediciones de resistencia en caliente y método de la resistencia:**
  - Baja tensión: $(190{,}5 \pm 0{,}1\text{ mV}, 1{,}0\text{ A}) \rightarrow R = 0{,}1905 \pm 0{,}0191\,\Omega$; promedio $\overline{R}_{\text{BT},c} = 0{,}235 \pm 0{,}035\,\Omega$.
  - Alta tensión: $(0{,}64 \pm 0{,}1\text{ V}, 1{,}0\text{ A}) \rightarrow R = 0{,}640 \pm 0{,}119\,\Omega$; promedio $\overline{R}_{\text{AT},c} = 0{,}750 \pm 0{,}088\,\Omega$.
  - Elevación de temperatura según COVENIN 3172-95 y ANSI/IEEE C57.12.91-2001:
    - $\Delta T = \frac{R_c - R_f}{R_f}(234{,}5 + T_1)$.
    - Devanado BT (nominal $1{,}0\text{ A}$): $\Delta T = 49{,}85 \pm 11{,}2~^{\circ}\mathrm{C} \Longrightarrow T_2 = 76{,}85~^{\circ}\mathrm{C}$.
    - Devanado BT (promedio): $\Delta T = 57{,}7 \pm 12{,}4~^{\circ}\mathrm{C} \Longrightarrow T_2 = 84{,}7~^{\circ}\mathrm{C}$.
    - Devanado AT (promedio): $\Delta T = 30{,}89 \pm 14{,}6~^{\circ}\mathrm{C} \Longrightarrow T_2 = 57{,}89~^{\circ}\mathrm{C}$.
- **Mediciones en carga resistiva e inductiva (motor):**
  - Cuadros completos de mediciones brutas e instrumentales con factor de escala vatimétrico $K_w = 10\text{ W/div}$.
  - Cálculo de potencia aparente $S = V \cdot I$, potencia activa $P = P_{\text{div}} \cdot K_w$, factor de potencia $\cos\varphi_2 = P_2/S_2$ y rendimiento $\eta_{\text{med}} = P_2/P_1$ con propagación formal de errores:
    - 1 kW: $S_1 = 490{,}5\text{ VA}$, $P_1 = 440\text{ W}$, $S_2 = 440{,}0\text{ VA}$, $P_2 = 420\text{ W}$, $\cos\varphi_2 = 0{,}955$, $\eta = 95{,}45 \pm 3{,}14\,\%$.
    - 800 W: $S_1 = 472{,}0\text{ VA}$, $P_1 = 400\text{ W}$, $S_2 = 374{,}0\text{ VA}$, $P_2 = 380\text{ W}$, $\cos\varphi_2 = 1{,}000$, $\eta = 95{,}00 \pm 3{,}45\,\%$.
    - 600 W: $S_1 = 262{,}9\text{ VA}$, $P_1 = 380\text{ W}$, $S_2 = 264{,}0\text{ VA}$, $P_2 = 380\text{ W}$, $\eta = 100{,}00 \pm 3{,}72\,\%$.
    - 400 W: $S_1 = 216{,}0\text{ VA}$, $P_1 = 180\text{ W}$, $S_2 = 172{,}0\text{ VA}$, $P_2 = 180\text{ W}$, $\eta = 100{,}00 \pm 7{,}86\,\%$.
    - 200 W: $S_1 = 270{,}0\text{ VA}$, $P_1 = 90\text{ W}$, $S_2 = 64{,}5\text{ VA}$, $P_2 = 90\text{ W}$, $\eta = 100{,}00 \pm 15{,}71\,\%$.
    - Carga Motriz (Motor L1-2): $I_1 = 6{,}0\text{ A}$, $S_1 = 708{,}0\text{ VA}$, $P_1 = 50\text{ W}$, $I_2 = 2{,}4\text{ A}$, $S_2 = 528{,}0\text{ VA}$, $P_2 = 50\text{ W}$, $\cos\varphi_2 = \mathbf{0{,}095}$, $\eta = 100{,}00 \pm 28{,}28\,\%$.

### 2. Sección de Análisis de Resultados (`texto/analisis de resultados.tex`)
- **Evolución del rendimiento frente a la carga:** Discusión profunda sobre el comportamiento en alta carga (1 kW y 800 W con $\eta \approx 95 - 95{,}5\,\%$ y pérdidas $P_{\text{perd}} \approx 20\text{ W}$), demostrando la meseta de máxima eficiencia.
- **Análisis metrológico de bajas cargas:** Justificación físico-metrológica de las lecturas idénticas en vatímetros analógicos de gran escala ($1500\text{ W}$, $10\text{ W/div}$), donde las pérdidas de vacío quedan enmascaradas en $\pm 1\text{ div}$ e incrementan la incertidumbre relativa ($\pm 15{,}7\,\%$), sustentando la necesidad de aplicar el método indirecto de pérdidas según COVENIN 3172-95.
- **Balance de potencias:** Contraste entre potencia aparente y activa, efecto de la corriente magnetizante de excitación en el primario ($S_1 > P_1$) y análisis de dispersión en cargas resistivas.
- **Efecto de la carga motriz (inductiva):** Demostración del colapso de la potencia activa ($50\text{ W}$) frente a la elevada corriente reactiva ($I_1 = 6\text{ A}$, $S_1 = 708\text{ VA}$, $\cos\varphi_2 = 0{,}095$), saturando térmicamente los conductores sin transferir trabajo útil al eje.
- **Análisis térmico normativo:** Evaluación de la elevación de temperatura en BT ($\Delta T \approx 50~^{\circ}\mathrm{C}$, $T_2 \approx 77~^{\circ}\mathrm{C}$) y AT ($\Delta T \approx 31~^{\circ}\mathrm{C}$), contrastando con la Clase de aislamiento térmico de COVENIN 536-94 y explicando la diferencia por disposición geométrica concéntrica y convección exterior. Análisis del incremento de resistencia (+19 %) y su repercusión en el rendimiento en caliente (-0,2 %).

### 3. Sección de Conclusiones (`texto/conclusiones.tex`)
- Redacción de 5 conclusiones técnicas formales, contundentes y cuantitativas basadas en los hallazgos experimentales:
  1. Eficiencia elevada en alta carga.
  2. Límites metrológicos de la medición directa en bajas potencias.
  3. Degradación del rendimiento y saturación de corriente por bajo factor de potencia en motores.
  4. Validez y no invasividad del método de la resistencia.
  5. Necesidad normativa de corrección de resistencia a la temperatura de referencia ($75~^{\circ}\mathrm{C}$).

## Verificación
1. **Compilación LaTeX:**
   - Comando ejecutado: `pdflatex -interaction=nonstopmode main.tex` (múltiples pasadas para resolución de índice y referencias cruzadas).
   - Resultado: Salida limpia sin errores (`Exit code 0`), sin referencias indefinidas ni warnings críticos.
   - Archivo generado: `maquinas-electricas-i/entregables/informes/Informe6/main.pdf` (28 páginas, 184 KB).
2. **Entorno general:**
   - Verificación ejecutada con `./init.sh` en la raíz del repositorio.
