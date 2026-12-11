# Historial de sesiones — maquinas-electricas-i

<!-- Formato: fecha | feature | estado -->
2026-05-27 | prelab_2 — Circuitos Magnéticos y Ciclo de Histéresis | done
2026-06-01 | tarea_circuitos_magneticos — Tarea Circuitos Magnéticos | done (aprobada por usuario)
2026-06-05 | prelab_3 — Circuito Magnético de un Contactor | done (aprobada por usuario)
2026-06-06 | prelab_1 — Instrumentos y Errores de Medición | awaiting_review
2026-06-06 | prelab_2 — Circuitos Magnéticos y Ciclo de Histéresis | awaiting_review
2026-06-19 | prelab_4 — Transformador Monofásico. Modelo | done
2026-09-25 | prelab_6 — Transformador Monofásico. Rendimiento | done
2026-10-01 | prelab_7 — Transformador Monofásico en Paralelo | done
2026-10-03 | informe_6 — Transformador Monofásico. Rendimiento (Completo) | awaiting_review
2026-10-07 | prelab_8 — Transformadores Trifásicos | awaiting_review

---

## 2026-10-03 — informe_6 — Transformador Monofásico. Rendimiento (Completo)

**Feature:** 14 (`informe_6`) — tipo `informe`

**Qué se hizo**
- Se inicializó la estructura modular completa del informe en `maquinas-electricas-i/entregables/informes/Informe6/` siguiendo la convención de `Informe5` e `Informe4`.
- Se incorporaron todas las mediciones de laboratorio provistas por el usuario:
  * Resistencia en frío y en caliente con propagación analítica de incertidumbres.
  * Elevación de temperatura ($\Delta T \approx 49{,}85~^{\circ}\mathrm{C}$ en BT) y temperatura final por el método de la resistencia según COVENIN 3172-95 y ANSI/IEEE C57.12.91-2001.
  * Curva de carga resistiva (1 kW a 200 W) con constante de escala vatimétrica $K_w = 10\text{ W/div}$, potencias aparentes ($S$), potencias activas ($P$), factor de potencia ($\cos\varphi$) y rendimiento ($\eta$).
  * Ensayo con carga inductiva/motriz evidenciando desfasaje y bajo factor de potencia ($\cos\varphi = 0{,}095$).
- Análisis de resultados exhaustivo abordando aspectos fenomenológicos, metrológicos (método directo vs. indirecto) y térmicos (clase de aislamiento térmico).
- Conclusiones técnicas definitivas respaldadas cuantitativamente.
- Compilación limpia con `pdflatex` generando `main.pdf` (28 páginas).
- Revisión técnica completada y aprobada por el subagente `reviewer` (ver `progress/review_informe_6.md`). Detalle en `progress/impl_informe_6.md`.
- Compilación limpia con `pdflatex` generando `main.pdf` (22 páginas).
- Revisión aprobada por subagente `reviewer` (ver `progress/review_informe_6.md`). Detalle en `progress/impl_informe_6.md`.


## 2026-09-25 — prelab_6 — Transformador Monofásico. Rendimiento

**Feature:** 12 (`prelab_6`) — tipo `prelaboratorio`

**Qué se hizo**

- Se extrajo la guía oficial
  `recursos/PRACTICA Tema III. Laboratorio de Maquinas I.Transformador Monofásico_Paralelo y Rendimiento.pdf`
  y se confirmó el mapeo prelab-N ↔ Práctica Nº N (prelab-4 = Práctica 4,
  prelab-5 = Práctica 5), de modo que **prelab-6 = Tema 2 del PDF =
  Práctica Nº 6 «Rendimiento de un Transformador Monofásico»**. La Práctica Nº 7
  (transformadores en paralelo) queda fuera de alcance: sería el prelab-7.
- Se creó `entregables/prelaboratorios/prelab-6/` replicando la estructura,
  el preámbulo, la nomenclatura de símbolos y el estilo de `prelab-4/` y
  `prelab-5/`: `main.tex`, `portada.tex`, `introduccion.tex`,
  `marco_teorico.tex`, `procedimiento.tex`, `tablas.tex` (+ `main.pdf`).
- Contenido: 11 subsecciones de marco teórico (18 ecuaciones) con la definición
  de rendimiento, la separación en pérdidas con y sin carga, la ecuación (2) de
  la guía, la condición de rendimiento máximo
  $I_2^* = \sqrt{P_{Fe}/R_{Cu}}$, el efecto de $\cos\varphi$ y de la
  temperatura, el método de la resistencia para la temperatura de ensayo, y la
  estimación de $S_n$ a partir del punto de $\eta$ máximo. 2 figuras `circuitikz`
  dibujadas. Procedimiento en Partes A (curva resistiva), B (temperatura por
  método de la resistencia en plena carga), C (punto con carga inductiva) y
  conclusión sobre potencia nominal, más advertencia y observaciones generales
  de la guía. 9 tablas de registro/predeterminación **en blanco** para el alumno.
- Bibliografía con 6 entradas, incluida la nueva `ieee5712`
  (ANSI/IEEE C57.12.91-2001), además de COVENIN 3172-95, COVENIN 536-94,
  Chapman, MIT Staff y Ras.

**Verificación**

- `scripts/compile-latex.sh main.tex` × 3 pasadas → `main.pdf` de **15 páginas
  A4**, con 0 `LaTeX Error`, 0 `Warning`, 0 `Overfull/Underfull \hbox`,
  0 `Missing character` y 0 referencias sin resolver (`??` = 0 en el PDF).
- `./init.sh` en la raíz → `[OK] Entorno listo` (exit 0).
- Revisión automática: **APROBADA** (6/6 criterios de aceptación cumplidos).
  Detalle en `progress/review_prelab_6.md`; implementación en
  `progress/impl_prelab_6.md`.

**Desviaciones aceptadas por el revisor**

- `main.tex` usa `\vspace{1em}` en vez de `\clearpage` antes de la bibliografía
  (con `\clearpage` el documento pasaba a 16 páginas).
- Símbolos en math mode escritos en ASCII (`P_{perd}`) porque los acentos UTF-8
  dentro de `$...$` producen `Missing character` con `inputenc`+`T1`.

**Pendiente para sesiones futuras**

- Parcial 1 de Máquinas Eléctricas I (feature 11, `pending`).

---

## 2026-10-01 — prelab_7 — Transformador Monofásico en Paralelo

**Feature:** 13 (`prelab_7`) — tipo `prelaboratorio`

**Qué se hizo**

- Se desarrolló íntegramente el **Tema 3 = Práctica Nº 7 «Transformador Monofásico en Paralelo»** (páginas 4--6 de la guía oficial `PRACTICA Tema III. Laboratorio de Maquinas I.Transformador Monofásico_Paralelo y Rendimiento.pdf`).
- Se creó `entregables/prelaboratorios/prelab-7/` replicando la estructura modular institucional de `prelab-4/`, `prelab-5/` y `prelab-6/`: `main.tex`, `portada.tex`, `introduccion.tex`, `marco_teorico.tex`, `procedimiento.tex`, `tablas.tex` (+ `main.pdf`).
- **Contenido técnico y teórico:**
  - Justificación en sistemas de potencia: confiabilidad ($N-1$), flexibilidad ante curvas de demanda y escalabilidad modular.
  - Estudio riguroso de las 4 condiciones para la puesta en paralelo: igualdad de tensiones nominales ($a_{Ta} = a_{Tb}$), concordancia de polaridad instantánea en bornes homólogos (con análisis del peligro de cortocircuito franco en caso de inversión de fase: $\Delta E_2 = 2 E_2$), igualdad de impedancias de cortocircuito en por unidad ($z_{cca,pu} = z_{ccb,pu}$) e igualdad de factores de potencia de cortocircuito ($\cos\varphi_{cca} = \cos\varphi_{ccb}$).
  - Esquema de conexión fiel a la Figura 1 de la guía dibujado en CircuiTikZ.
  - Circuito equivalente referido al secundario dibujado en CircuiTikZ.
  - Deducción matemática completa de la tensión secundaria diferencial $\Delta E_2 = U_1 (1/a_{Ta} - 1/a_{Tb}) \approx U_2 \Delta a$ y de la corriente circulatoria de vacío $I_{circ} = |\Delta E_2| / |Z'_{cca} + Z'_{ccb}|$.
  - Deducción bajo carga mediante Teorema de Millman y leyes de Kirchhoff, demostrando la superposición analítica de la corriente de carga útil y la corriente circulatoria interna: $I_{a2} = I_{a,carga} + I_{circ}$ e $I_{b2} = I_{b,carga} - I_{circ}$.
  - Repartición de potencia en magnitudes por unidad: $S_a/S_b = (S_{na}/S_{nb})(z_{ccb,pu}/z_{cca,pu})$ y pérdida de capacidad instalada admisible cuando las impedancias en por unidad no son idénticas.
  - Procedimiento experimental estructurado en 4 fases: caracterización previa de $T_b$ (polaridad y cortocircuito), comprobación previa con voltímetro entre secundarios con $SW_2$ abierto, ensayo en vacío y ensayo bajo carga resistiva en 5 escalones.
  - Recuadro mandatorio de advertencia de seguridad con uso estricto de VARIAC y breaker, y solicitud de autorización docente.
  - 9 tablas de registro metrológico y predeterminación analítica en formato `tabularx` listas para el laboratorio.
  - Bibliografía completa con 6 referencias normalizadas: Chapman, MIT Staff, Ras, COVENIN 3172-95, COVENIN 536-94 y ANSI/IEEE C57.12.91-2001.

**Verificación**

- `scripts/compile-latex.sh main.tex` × múltiples pasadas $\rightarrow$ `main.pdf` de **23 páginas A4**, con 0 `LaTeX Error`, 0 `Warning`, 0 `Missing character` y 0 referencias sin resolver (`??` = 0). Tamaño estabilizado en 373.395 bytes.
- `./init.sh` en la raíz del repositorio $\rightarrow$ `[OK] Entorno listo` (código de salida 0).
- Revisión técnica automática: **APROBADO** (7/7 criterios de aceptación cumplidos). Detalle en `progress/review_prelab_7.md`; memoria de implementación en `progress/impl_prelab_7.md`.

---

## 2026-10-07 — prelab_8 — Transformadores Trifásicos

**Feature:** 15 (`prelab_8`) — tipo `prelaboratorio`

**Qué se hizo**
- Se extrajo e interpretó la guía oficial `recursos/PRACTICA Tema IV. Laboratorio de Maquinas I.Transformador Trifasico.pdf` (Tema IV, Práctica Nº 8).
- Se implementó la estructura modular completa del documento en `entregables/prelaboratorios/prelab-8/`: `main.tex`, `portada.tex`, `introduccion.tex`, `marco_teorico.tex`, `procedimiento.tex`, `tablas.tex` y `main.pdf`.
- **Marco teórico exhaustivo (28 ecuaciones):**
  * Comparación de bancos con unidades monofásicas vs. transformadores integrados de 3 y 5 columnas; condiciones electrotécnicas de conformación del banco.
  * Relaciones fasoriales de la conexión Estrella-Estrella (Y-Y), grupo Yy0.
  * No linealidad magnética por saturación e histéresis y desarrollo en serie de Fourier del tercer armónico de excitación ($180\,\mathrm{Hz}$).
  * Análisis en vacío: régimen a 4 hilos (con neutro) vs. 3 hilos (sin neutro), demostración analítica de la naturaleza homopolar del tercer armónico, bloqueo por LCK en 3 hilos, achatamiento de flujo en la cresta y deducción de la sobretensión aguda en la tensión fase-neutro con factor multiplicador 3, demostración de cancelación de armónicos en tensiones de línea ($v_{ab3} = 0$), y oscilación del neutro flotante ($180\,\mathrm{Hz}$).
  * Régimen bajo cargas lineales: regulación balanceada y desbalance severo monofásico (explicación físico-matemática del desplazamiento masivo del neutro hacia la fase cargada y sobretensión de hasta $\sqrt{3}V_f$ en fases sanas por la alta impedancia de magnetización $Z_m$).
  * Acción mitigadora del devanado terciario en delta ($\Delta$ terciario): circulación de corrientes homopolares que restauran el flujo senoidal y reducen la impedancia homopolar a $Z_{cc,\Delta}$, estabilizando el punto neutro sin requerir hilo neutro primario.
  * Cargas no lineales con rectificadores y carga inductiva $RL$: puente rectificador trifásico de 6 pulsos (corriente cuasi-cuadrada de $120^\circ$, espectro $h = 6k \pm 1$, ausencia de armónicos triplen, corriente nula por el neutro, muescas de conmutación) vs. puente rectificador monofásico de onda completa (inyección masiva de armónicos impares y triplen al neutro y distorsión de $V_{nN_f}$).
  * Metodología metrológica y normas de seguridad en osciloscopio: prevención de cortocircuitos por bucles de masa, sondas diferenciales y parámetros cuantitativos a consignar.
- **Procedimiento experimental estructurado en 6 fases con 5 diagramas vectoriales CircuiTikZ:**
  * Fase 1: Verificación de relaciones de transformación y polaridad de las tres unidades.
  * Fase 2 (Fig. 1 CircuiTikZ): Ensayo en vacío a 4 y 3 hilos, identificando sondas de osciloscopio CH1--CH4.
  * Fase 3 (Fig. 2 CircuiTikZ): Carga trifásica lineal balanceada a 4 y 3 hilos ($U = f(I)$).
  * Fase 4 (Fig. 3 CircuiTikZ): Carga monofásica en fase $a$ bajo 4 regímenes (con/sin neutro, con/sin delta terciaria).
  * Fase 5 (Fig. 4 CircuiTikZ): Carga no lineal trifásica con puente rectificador hexafásico y carga $RL$.
  * Fase 6 (Fig. 5 CircuiTikZ): Carga no lineal monofásica con puente de onda completa y carga $RL$.
- **Tablas de mediciones (7 cuadros estructurados):**
  * Cuadro 1 (datos de placa), Cuadro 2 (vacío con/sin neutro), Cuadro 3 (carga balanceada), Cuadro 4 (carga monofásica y estabilidad de neutro), Cuadro 5 (rectificador trifásico), Cuadro 6 (rectificador monofásico), Cuadro 7 (bitácora de oscilogramas 1 a 10 con puntos de medición y análisis morfológico).
- **Bibliografía:** Chapman, MIT Staff, Ras, COVENIN 3172-95, COVENIN 536-94 y ANSI/IEEE C57.12.91-2001.

**Verificación**
- `compile-latex.sh` × 3 pasadas $\rightarrow$ `main.pdf` de **31 páginas A4**, con 0 `LaTeX Error`, 0 `Warning` y 0 referencias sin resolver (`??` = 0).
- `./init.sh` en la raíz del repositorio $\rightarrow$ `[OK] Entorno listo` (exit 0).
- Revisión técnica completada y aprobada (ver `progress/review_prelab_8.md`). Detalle en `progress/impl_prelab_8.md`. Estado establecido en `awaiting_review`.



