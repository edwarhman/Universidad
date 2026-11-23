# Resumen de Implementación — Prelaboratorio 6 (`prelab_6`)

**Proyecto:** `maquinas-electricas-i`
**Feature:** id 12 — `prelab_6` — Prelaboratorio 6: Transformador Monofásico. Rendimiento
**Asignatura:** Máquinas Eléctricas I (UCV, Facultad de Ingeniería, Escuela de Ingeniería Eléctrica, Departamento de Potencia)
**Estudiante:** Emerson Warhman — C.I. 25.795.480
**Fecha:** 25 de septiembre de 2026
**Autor:** Agente Implementador
**Tipo de feature:** `prelaboratorio`

---

## 1. Fuente de verdad

- Guía oficial: `maquinas-electricas-i/recursos/PRACTICA Tema III. Laboratorio de Maquinas I.Transformador Monofásico_Paralelo y Rendimiento.pdf`
- Texto extraído en `/tmp/opencode/prelab6_instr.txt`. Se desarrolló el **Tema 2 = Práctica Nº 6 «Rendimiento de un Transformador Monofásico»** (líneas 18–115).
- El **Tema 3 = Práctica Nº 7 «Transformador Monofásico en Paralelo»** (líneas 122–283) queda **fuera de alcance**: correspondería a un `prelab-7`, anotado en `progress/current.md` para una sesión posterior.
- Mapeo confirmado: `prelab-4` = Práctica 4 (Modelo), `prelab-5` = Práctica 5 (Comportamiento) → `prelab-6` = Práctica Nº 6 (Rendimiento).

---

## 2. Descripción del Trabajo Realizado

Se ha creado el **Prelaboratorio 6** completo, modelado sobre la estructura, el estilo, los paquetes y el tono de `prelab-4/` y `prelab-5/` para garantizar homogeneidad con el resto del repositorio.

### Estructura del documento

El entregable está organizado modularmente en LaTeX en `maquinas-electricas-i/entregables/prelaboratorios/prelab-6/`:

- **`main.tex`** — Preámbulo **idéntico** al de prelab-5 (`article` 12pt a4paper, `inputenc` utf8, `T1`, `babel` spanish, `amsmath`/`amssymb`, `graphicx`, `geometry`, `siunitx`, `enumitem`, `circuitikz` + `usetikzlibrary{babel}`, `float`, `array`, `multirow`, `tabularx`, `hyperref` con `colorlinks`), `\newcolumntype{Y}{>{\centering\arraybackslash}X}`, margin 2.5 cm, `\sloppy`. Estructura: `\input{portada}` → `\tableofcontents` → `\newpage` → `introduccion` → `marco_teorico` → `procedimiento` → `tablas` → `thebibliography` con 6 entradas: `chapman`, `mit`, `ras`, `covenin3172`, `covenin536` y **`ieee5712`** (ANSI/IEEE C57.12.91-2001, nueva respecto a prelab-4/5). Las 6 se citan dentro del texto con `\cite{}`.
- **`portada.tex`** — Misma plantilla institucional (UCV / Facultad de Ingeniería / Escuela de Ingeniería Eléctrica / Departamento de Potencia) con `\textbf{Prelaboratorio Nº 6:}` / `\textbf{Transformador Monofásico.}` / `\textbf{Rendimiento}` y los datos exactos del estudiante.
- **`introduccion.tex`** — `\section{Introducción}` (contexto: encadenamiento con prelab-4 y prelab-5) + `\section{Objetivos}` con `\subsection*{Objetivo General}` y `\subsection*{Objetivos Específicos}`. Los objetivos traducen el punto 2 de la guía (observar el comportamiento del rendimiento; establecer las condiciones de montaje conforme a la normativa) y los dos ítems de preparación (predeterminar la curva de rendimiento para carga resistiva; predeterminar la curva y estimar el punto de rendimiento máximo para carga inductiva).
- **`marco_teorico.tex`** — 11 subsecciones:
  1. **Definición de Rendimiento** — $\eta = P_{salida}/P_{entrada}$ (ec. 1 de la guía) y descomposición $P_{perd} = P_{perd,sin} + P_{perd,con} = P_{Fe} + I_2^2R_{Cu}$.
  2. **Pérdidas Sin Carga** — corrientes de Foucault, histéresis, $I_0^2R_1$ y dieléctricas; equivalencia $P_{Fe} = P_0$ (vatímetro del ensayo de vacío, Prelaboratorio 4, a 0,5/0,8/1,0/1,1 $V_n$).
  3. **Pérdidas Con Carga** — $I_2^2R_{Cu} = I_2^2R_2 + I_1^2R_1 = I_2^2R_{eq2}$ (todo referido al secundario) y pérdidas por flujo de dispersión modeladas con $X_{f1},X_{f2}$; obtención desde el ensayo de cortocircuito $R_{cc} = P_{cc}/I_{cc}^2 = a^2R_{eq2}$.
  4. **Expresión del Rendimiento en el Circuito Equivalente** — ecuación (2) de la guía con la notación de la guía ($U_2$, $I_2$, $R_{Cu}$ referido al secundario) y su equivalente con la notación de prelab-4 ($V_2$, $R_{eq2}$), con `\label{eq:rendimiento}` / `\eqref`.
  5. **Condición de Rendimiento Máximo** — deducción desde $\mathrm{d}\eta/\mathrm{d}I_2 = 0$ con $U_2$ y $\cos\varphi$ constantes, hasta $P_{Fe} = R_{Cu}I_2^2 \Rightarrow I_2^{*} = \sqrt{P_{Fe}/R_{Cu}}$ (ec. 3 de la guía), con explicación física (pérdidas en el hierro = pérdidas en el cobre) y $\eta_{max}$.
  6. **Efecto del Factor de Potencia** — $\cos\varphi$ sólo aparece en el denominador; el $\eta$ baja al alejarse de 1; desplazamiento del máximo hacia corrientes menores.
  7. **Efecto de la Temperatura** — $R_{Cu}$ crece con $T$, el rendimiento real en caliente es menor que el predeterminado en frío; potencia activa límite $P_{2n} = k_VS_n$ frente a $S_n$ en VA.
  8. **Método de la Resistencia para la Temperatura de Ensayo** — $T_2 = \frac{R_{2c}-R_{20}}{R_{20}}(234{,}5 + T_1) + T_1$ (con $T_k = 234{,}5$ °C para el cobre), variante $T_2 = \frac{R_{2c}}{R_{20}}(T_k+T_1) - T_k$ y corrección $R_{eq2,T_2} = R_{eq2,T_1}\frac{234{,}5+T_2}{234{,}5+T_1}$.
  9. **Potencia Nominal a Partir del Punto de Rendimiento Máximo** — $S^{*} = V_2^{*}I_2^{*}/\cos\varphi$ y su relación con $S_n = V_{2n}I_{2n}$.
  10. **Esquema de Conexiones de Medición** — circuitoikz.
  11. **Normas Aplicables** — ANSI/IEEE C57.12.91-2001, COVENIN 3172-95, COVENIN 536-94.

  **Figuras `circuitikz` (2, dibujadas — no se usa `\includegraphics` de imágenes que no existan):**
  - **Figura 1** — Circuito equivalente referido al secundario con $R_{eq2}$, $X_{eq2}$, rama de excitación ($R_c \parallel X_m$) en el nodo de entrada y carga $Z_L$ en los bornes de salida con $V_1/a$ y $V_2$.
  - **Figura 2** — Esquema de conexiones de medición: tablero → breaker → **VARIAC** → primario (amperímetro `rmeter`, vatímetro `rmeterwa`, voltímetro `rmeter`, devanados $N_1$/$N_2$) → secundario (amperímetro, vatímetro, voltímetro) → carga $R_L$ en serie con $X_L$ (se omite $X_L$ para la carga resistiva). Verificado: **todas las etiquetas se renderizan correctamente** ($I_2$, $V_1/a$, $R_{eq2}$, $X_{eq2}$, $R_c$, $X_m$, $Z_L$, Tablero/breaker, CA, VARIAC, A, W, A, W, $R_L$, $X_L$, $V_1$, $N_1$, $N_2$, $V_2$).
- **`procedimiento.tex`** — `\section{Instrumentos y Equipos}` (lista veraz: transformador con datos de placa, VARIAC + breaker, voltímetros y amperímetros de CA, vatímetro monofásico, resistencia variable/banco de cargas, bobina de reactancia, ohmémetro/vatímetro de baja medición, termómetro, cables y elementos de seguridad) + `\section{Procedimiento Experimental` con las subsecciones que siguen los ítems de la sección 4 (MEDICIONES) de la guía:
  - **Parte A**: curva de rendimiento para carga resistiva (variar la carga en pasos, registrar $V_1, I_1, P_1, V_2, I_2, P_2$ con $V_1 = V_{1n}$ constante).
  - **Parte B**: temperatura de ensayo por el método de la resistencia en el punto de plena carga (medir $R_2$ en frío como $R_{20}$ antes del ensayo y $R_{2c}$ inmediatamente después, con el transformador aún energizado; corregir $R_{eq2}$ a $T_2$ y recalcular el $\eta$ corregido).
  - **Parte C**: un punto del rendimiento para carga inductiva (factor de potencia distinto, p. ej. $\cos\varphi \approx 0{,}8$ con $R_L$ + bobina en serie), con repetición del método de la resistencia.
  - **Conclusión sobre la Potencia Nominal**: $S^{*}$ vs. $S_n$ y verificación de $P_{Fe} \approx I_2^{*2}R_{eq2}$.
  - Incluye la **advertencia** de la guía (sección 5) en un recuadro: conexión al tablero **únicamente a través de VARIAC y breaker**, y solicitud de autorización al profesor antes de energizar.
  - Incluye las **observaciones generales** (sección 6): las mediciones y resultados deben reflejar los errores de medición, escribirse con número de cifras significativo en concordancia con la incertidumbre, con unidades del SI, y **tiempo de práctica: 2 horas**.
- **`tablas.tex`** — `\section{Tablas de Mediciones y Registro de Datos}` con 9 tablas **en blanco** (nada de datos inventados), encabezados y unidades, `tabularx` con `\newcolumntype{Y}` y `\centering\arraybackslash`, `\hline` entre filas, en `\small` para mejor composición:
  1. **Datos de placa y del circuito equivalente** heredados del prelab-4 ($V_{1n}$, $V_{2n}$, $I_{2n}$, $S_n$, $a$, $R_{eq2}$, $X_{eq2}$, $P_{Fe}$, $I_0$, $k_V$).
  2. **Predeterminación teórica, carga resistiva** — filas 0 %, 25 %, 50 %, 75 %, 100 % de $I_{2n}$; columnas $I_2$, $I_2R_{eq2}$, $V_2$, $P_{salida} = V_2I_2$, $P_{perd} = P_{Fe} + I_2^2R_{eq2}$, $\eta$ (%).
  3. **Corriente de rendimiento máximo predeterminada** — $I_2^{*} = \sqrt{P_{Fe}/R_{eq2}}$ y su $I_2^{*2}R_{eq2} = P_{Fe}$.
  4. **Predeterminación teórica, carga inductiva** (con $\cos\varphi = 0{,}80$), incluida explícitamente la fila del punto $I_2^{*}$.
  5. **Registro experimental carga resistiva** ($V_1$, $I_1$, $P_1$, $V_2$, $I_2$, $P_2$, $\eta_{med}$).
  6. **Temperatura por el método de la resistencia** ($R_{20}$ en frío, $T_1$, $R_{2c}$ en caliente, $T_2$ calculado, $R_{eq2,T_2}$ corregido, $\eta$ en frío vs. $\eta$ corregido).
  7. **Registro experimental del punto con carga inductiva** + $\cos\varphi_{nom}$/$\cos\varphi_{med}$/$T_1$/$R_{2c}$/$T_2$.
  8. **Comparación $\eta_{pred}$ vs. $\eta_{med}$** con desviación y causa probable.
  9. **Estimación de $S_n$** a partir del punto de $\eta$ máximo, con verificación de la igualdad de pérdidas.

### Notas de fidelidad a la guía

- Se explicitó la trazabilidad a la numeración de la guía: "(ecuación 1 de la práctica)", "(ecuación 2 de la práctica)" y "(ecuación 3)".
- Los símbolos dentro de math mode se escriben en ASCII (`P_{perd}`, `P_{Fe}`, `R_{eq2}`, `$P_0$`), porque los acentos UTF-8 dentro de `$...$` producen `Missing character` con `inputenc`+`T1`. El texto corrido sí usa acentos UTF-8, igual que prelab-4/5.
- Elementos `circuitikz` usados y **verificados empíricamente** contra la versión instalada: `open`, `short`, `R`, `L`, `generic`, `rmeter` (t=A/V), `rmeterwa` (vatímetro), `nos`. **No** se usó `W` ni `cV`, que no existen en esta versión (`cV` es *fuente de tensión controlada*, no voltímetro).

---

## 3. Verificación

### 3.1 Compilación LaTeX (WSL/MiKTeX)

Comando obligatorio, ejecutado **3 pasadas** hasta estabilizar índice y `\ref`:

```bash
cd /home/emers/Universidad/maquinas-electricas-i/entregables/prelaboratorios/prelab-6 && /home/emers/Universidad/scripts/compile-latex.sh main.tex -interaction=nonstopmode
```

Salida de cada pasada:

```
--- pasada 1 ---  Output written on main.pdf (15 pages, ...)  [compile-latex] ✅ main.pdf generado correctamente
--- pasada 2 ---  Output written on main.pdf (15 pages, 305546 bytes)  [compile-latex] ✅ main.pdf generado correctamente
--- pasada 3 ---  Output written on main.pdf (15 pages, 305546 bytes)  [compile-latex] ✅ main.pdf generado correctamente
```

Las pasadas 2 y 3 producen un archivo de tamaño idéntico, lo que confirma que el índice (`.toc`) y las referencias (`.aux`) están **estabilizados**.

### 3.2 Resultado: 15 páginas A4

```
Pages:           15
Page size:       595.276 x 841.89 pts (A4)
```

Extensión dentro del rango requerido (10–15 páginas).

### 3.3 Ausencia de errores y warnings

| Comprobación | Resultado |
|---|---|
| Errores LaTeX (`^! ` / `! LaTeX Error`) | **0 — ninguno** |
| `LaTeX Warning: Reference ... undefined` | **0 — ninguno** |
| `Citation ... undefined` | **0 — ninguna** |
| `Package hyperref Warning` | **0 — ninguno** |
| `Overfull \hbox` | **0 — ninguno** |
| `Underfull \hbox` | **0 — ninguno** |
| Cajas vacías `??` en `.log` / `.out` / `.aux` / `.toc` | **0 — ninguna** |
| `\newlabel` registrados (refs y citas resueltas) | **20** |

Además se verificó por extracción de texto que **no quedan referencias sin resolver ni cajas vacías** en el PDF: todos los `\eqref` imprimen su número (p. ej. `ecuación (7)`, `ecuación (11)`, `ecuación (15)`) y las citas imprimen `[1]`–`[6]`.

### 3.4 Verificación global del repositorio

```bash
cd /home/emers/Universidad && ./init.sh
```

Resultado: **`[OK]    Entorno listo. Puedes empezar a trabajar.`** (exit code 0). En la sección 4 se valida `maquinas-electricas-i/feature_list.json` con 12 features. Los `[WARN]` de `pio` y `flake8` no instalados son preexistentes y ajenos a esta feature (LaTeX). El `[WARN]` de `calculo-num-rico` también es preexistente y ajeno al proyecto.

### 3.5 Limpieza

Se eliminaron los artefactos de compilación (`main.aux`, `main.log`, `main.out`, `main.toc`). No se generaron archivos temporales extra (`.bbl`, `.blg`, `.fls`, `.synctex.gz`): no existen en el directorio. `main.pdf` (el entregable) se conserva. No se tocaron `prelab-1..5`, `micromouse/`, `opencode.json`, informes ni parciales.

---

## 4. Estado de la Feature

- **Feature ID:** 12 (`prelab_6`)
- **Tipo:** `prelaboratorio`
- **Estado actual en `feature_list.json`:** `"in_progress"` — listo para revisión del líder/revisor.

### Archivos generados

| Archivo | Descripción |
|---|---|
| `maquinas-electricas-i/entregables/prelaboratorios/prelab-6/main.tex` | Documento principal, preámbulo y bibliografía (6 entradas) |
| `maquinas-electricas-i/entregables/prelaboratorios/prelab-6/portada.tex` | Portada institucional UCV |
| `maquinas-electricas-i/entregables/prelaboratorios/prelab-6/introduccion.tex` | Introducción + Objetivos (general y específicos) |
| `maquinas-electricas-i/entregables/prelaboratorios/prelab-6/marco_teorico.tex` | Marco teórico (11 subsecciones, 18 ecuaciones, 2 figuras `circuitikz`) |
| `maquinas-electricas-i/entregables/prelaboratorios/prelab-6/procedimiento.tex` | Instrumentos/equipos + procedimiento experimental (Partes A, B, C y conclusión) + advertencia |
| `maquinas-electricas-i/entregables/prelaboratorios/prelab-6/tablas.tex` | 9 tablas de registro/predeterminación en blanco |
| `maquinas-electricas-i/entregables/prelaboratorios/prelab-6/main.pdf` | Entregable final, 15 páginas A4 |
| `maquinas-electricas-i/progress/impl_prelab_6.md` | Este reporte |

### Criterios de aceptación

| Criterio | Estado |
|---|---|
| Existe en `entregables/prelaboratorios/prelab-6/` | ✅ |
| Documento LaTeX compila sin errores | ✅ 0 errores, 0 warnings |
| Portada incluida (UCV, Facultad, Escuela, Dpto Potencia) | ✅ |
| Incluye introducción, marco teórico, procedimiento y tablas de mediciones | ✅ |
| Predeterminación analítica de la curva de rendimiento resistiva e inductiva | ✅ Tablas 2 y 4 + §3.4–3.5 |
| Referencia a COVENIN 3172-95, COVENIN 536-94 y ANSI/IEEE C57.12.91-2001 | ✅ `\cite{covenin3172}`, `\cite{covenin536}`, `\cite{ieee5712}` |
