# Resumen de Implementación — Prelaboratorio 8 (`prelab_8`)

**Proyecto:** `maquinas-electricas-i`  
**Feature:** id 15 — `prelab_8` — Prelaboratorio 8: Transformadores Trifásicos  
**Asignatura:** Máquinas Eléctricas I (UCV, Facultad de Ingeniería, Escuela de Ingeniería Eléctrica, Departamento de Potencia)  
**Estudiante:** Emerson Warhman — C.I. 25.795.480  
**Fecha:** 7 de octubre de 2026  
**Autor:** Agente Implementador  
**Tipo de feature:** `prelaboratorio`  

---

## 1. Fuente de Verdad y Alcance

- **Documento oficial de referencia:** `recursos/PRACTICA Tema IV. Laboratorio de Maquinas I.Transformador Trifasico.pdf` (UCV, Facultad de Ingeniería, Escuela de Ingeniería Eléctrica, Departamento de Potencia).
- **Tema desarrollado:** **Tema IV — Práctica Nº 8 «Transformador Trifásico»**.
- **Encadenamiento y continuidad curricular:**
  - *Prelaboratorio 4:* Modelo circuital y caracterización de parámetros ($R_{cc}, X_{cc}, R_{Fe}, X_m$) según COVENIN 3172-95.
  - *Prelaboratorio 5:* Comportamiento bajo carga y regulación de tensión.
  - *Prelaboratorio 6:* Rendimiento energético, separación de pérdidas y método de elevación de temperatura según COVENIN 536-94 y ANSI/IEEE C57.12.91-2001.
  - *Prelaboratorio 7:* Acoplamiento y operación en paralelo de unidades monofásicas ($T_a \parallel T_b$).
  - **Prelaboratorio 8:** Conformación de bancos trifásicos a partir de unidades monofásicas independientes en conexión Estrella-Estrella (Y-Y), influencia del neutro y del devanado terciario en delta ($\Delta$), comportamiento ante cargas lineales (balanceadas y desbalanceadas monofásicas) y no lineales (rectificador trifásico hexafásico y monofásico con carga inductiva $RL$).

---

## 2. Descripción de la Estructura Modular (`entregables/prelaboratorios/prelab-8/`)

Se ha implementado la estructura modular completa del documento en LaTeX respetando la arquitectura de los prelaboratorios precedentes:

1. **`main.tex`:**
   - Preámbulo con paquetes de alta calidad: `babel` (español), `amsmath`, `amssymb`, `geometry` (márgenes $2{,}5\,\mathrm{cm}$), `circuitikz` (con biblioteca `babel`), `tabularx`, `multirow`, `hyperref` con metadatos limpios, e inclusión secuencial de módulos.
   - Bibliografía completa (`thebibliography`) con 6 referencias clave: Chapman, MIT Staff, Ras, COVENIN 3172-95, COVENIN 536-94 y ANSI/IEEE C57.12.91-2001.

2. **`portada.tex`:**
   - Portada institucional UCV (Facultad de Ingeniería, Escuela de Ingeniería Eléctrica, Departamento de Potencia), título completo y datos del estudiante.

3. **`introduccion.tex`:**
   - Justificación técnica en sistemas de potencia: bancos conformados por unidades monofásicas vs. transformadores trifásicos integrados de tres y cinco columnas.
   - Síntesis de los fenómenos electromagnéticos en la conexión Y-Y: tercer armónico en vacío, inestabilidad de neutro ante desbalance, rol compensador del devanado terciario en delta, y distorsión ante cargas no lineales.
   - Objetivo general y 9 objetivos específicos exhaustivos alineados punto por punto con la guía de laboratorio.

4. **`marco_teorico.tex`:**
   - 8 subsecciones teóricas y físico-matemáticas profundas con 28 ecuaciones numeradas:
     * *3.1:* Bancos monofásicos vs. transformadores integrados. Reluctancia homopolar y condiciones de conformación del banco ($a_1=a_2=a_3$, $S_{n1}=S_{n2}=S_{n3}$, polaridad instantánea en bornes homólogos).
     * *3.2:* Conexión Estrella-Estrella (Y-Y): relaciones fasoriales, tensiones de fase vs. línea ($V_L = \sqrt{3}V_f \angle 30^\circ$), relación $a_{banco}=a$, grupo Yy0.
     * *3.3:* No linealidad magnética por histéresis y saturación. Requerimiento de tercer armónico ($180\,\mathrm{Hz}$) en la corriente de magnetización para flujo senoidal; desarrollo en serie de Fourier.
     * *3.4:* Análisis en vacío con neutro (4 hilos) vs. sin neutro (3 hilos): demostración analítica de la propiedad homopolar ($i_{a3} = i_{b3} = i_{c3}$), bloqueo por LCK en 3 hilos ($i_{a3}=0$), achatamiento del flujo magnético ($\Phi(t) = \Phi_1\sin\omega t - \Phi_3\sin 3\omega t$), deducción de la fuerza electromotriz aguzada ($e_3 \propto 3\omega \Phi_3$) con factor multiplicador 3, sobretensión dieléctrica de cresta ($40\text{--}60\,\%$), demostración de cancelación en tensiones de línea ($v_{ab3} = 0$), y oscilación del potencial de neutro flotante ($v_{nN_f}$).
     * *3.5:* Comportamiento bajo cargas lineales balanceadas y desbalanceadas monofásicas. Deducción fasorial del desplazamiento masivo del neutro primario sin hilo neutro ($V_{AN} \to 0$, $V_{BN}, V_{CN} \to \sqrt{3}V_f$) debido a la alta impedancia de magnetización $Z_m$, frente a la respuesta estable con neutro primario.
     * *3.6:* Acción mitigadora del devanado terciario en delta ($\Delta$ terciario): circulación de tercer armónico homopolar ($I_{3,\Delta} = E_{t3}/Z_{\Delta 3}$) que restituye el flujo senoidal sin neutro primario; reducción de la impedancia homopolar ante cargas desbalanceadas a la impedancia de dispersión $Z_{cc,\Delta}$, estabilizando el punto neutro.
     * *3.7:* Cargas no lineales con rectificadores y carga $RL$: puente rectificador trifásico de 6 pulsos (corriente cuasi-cuadrada de $120^\circ$, espectro armónico $h = 6k \pm 1$, ausencia de armónicos triplen, corriente de neutro teórica $I_N \approx 0$, muescas de conmutación) vs. puente rectificador monofásico de onda completa (inyección masiva de armónicos impares y triplen, sobrecarga homopolar del neutro secundario y distorsión de $V_{nN_f}$).
     * *3.8:* Metodología de osciloscopio: normas de seguridad contra bucles de tierra, uso de sondas diferenciales, parámetros cuantitativos exigidos (amplitud $V_{pk}/V_{rms}$, periodo, frecuencia y armónicos, cruce por cero, distorsión, relación de fase).

5. **`procedimiento.tex`:**
   - Relación completa de instrumentos, equipos y componentes.
   - 6 fases de procedimiento experimental paso a paso con esquemas CircuiTikZ vectoriales:
     * *Fase 1:* Verificación previa de relaciones de transformación y polaridad de las tres unidades.
     * *Fase 2 (Figura 1 en CircuiTikZ):* Ensayo en vacío a 4 hilos (con neutro) y a 3 hilos (sin neutro), con identificación de sondas de osciloscopio CH1 a CH4.
     * *Fase 3 (Figura 2 en CircuiTikZ):* Carga lineal trifásica balanceada a 4 hilos y 3 hilos, característica $U = f(I)$ y formas de onda.
     * *Fase 4 (Figura 3 en CircuiTikZ):* Carga monofásica en fase $a$: 4 casos (sin $\Delta$ con neutro, sin $\Delta$ sin neutro, con $\Delta$ con neutro, con $\Delta$ sin neutro).
     * *Fase 5 (Figura 4 en CircuiTikZ):* Carga no lineal trifásica con puente rectificador de 6 diodos y carga $RL$.
     * *Fase 6 (Figura 5 en CircuiTikZ):* Carga no lineal monofásica con puente de 4 diodos y carga $RL$.

6. **`tablas.tex`:**
   - 7 cuadros de registro metrológico estructurados para llenado directo en laboratorio:
     * *Cuadro 1:* Datos de placa de las tres unidades ($T_A, T_B, T_C$).
     * *Cuadro 2:* Mediciones en vacío a 4 hilos vs. 3 hilos (tensiones fase y línea, corrientes, sobretensión pico, $V_{nN_f}$).
     * *Cuadro 3:* Regulación $U = f(I)$ ante carga trifásica simétrica a 4 y 3 hilos.
     * *Cuadro 4:* Comparación sistemática de los 4 casos de desbalance monofásico (estabilidad de neutro y acción de la delta terciaria).
     * *Cuadro 5:* Carga no lineal trifásica (magnitudes RMS, rizado, corriente de neutro y $V_{nN_f}$).
     * *Cuadro 6:* Carga no lineal monofásica (magnitudes RMS, CC, corriente de neutro y $V_{nN_f}$).
     * *Cuadro 7:* Bitácora metrológica de oscilogramas (Oscilogramas 1 a 10 con canales, puntos de conexión, amplitudes, periodos y análisis morfológico).

---

## 3. Verificación de Compilación y Calidad

- Compilación ejecutada mediante `scripts/compile-latex.sh main.tex -interaction=nonstopmode` (3 pasadas completas).
- Resultado:
  - Documento generado: `entregables/prelaboratorios/prelab-8/main.pdf`
  - Número de páginas: **31 páginas A4**.
  - Errores en `main.log`: **0 errores**.
  - Advertencias en `main.log`: **0 advertencias**.
  - Referencias sin resolver (`??`): **0**.
- Verificación del repositorio:
  - `./init.sh`: Código de salida 0 (`[OK] Entorno listo`).
