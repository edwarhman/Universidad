# Resumen de Implementación — Prelaboratorio 7 (`prelab_7`)

**Proyecto:** `maquinas-electricas-i`  
**Feature:** id 13 — `prelab_7` — Prelaboratorio 7: Transformador Monofásico en Paralelo  
**Asignatura:** Máquinas Eléctricas I (UCV, Facultad de Ingeniería, Escuela de Ingeniería Eléctrica, Departamento de Potencia)  
**Estudiante:** Emerson Warhman — C.I. 25.795.480  
**Fecha:** 1 de octubre de 2026 (Actualizado con diagramas de conexión para cada ensayo)  
**Autor:** Agente Implementador  
**Tipo de feature:** `prelaboratorio`  

---

## 1. Fuente de verdad

- Guía oficial: `maquinas-electricas-i/recursos/PRACTICA Tema III. Laboratorio de Maquinas I.Transformador Monofásico_Paralelo y Rendimiento.pdf`
- Sección desarrollada: **Tema 3 = Práctica Nº 7 «Transformador Monofásico en Paralelo»** (páginas 4--6 del documento oficial).
- Encadenamiento académico:
  - Prelaboratorio 4: Modelo y parámetros del circuito equivalente de $T_a$ (ensayos de polaridad y cortocircuito).
  - Prelaboratorio 5: Comportamiento bajo carga y regulación de tensión.
  - Prelaboratorio 6: Rendimiento, separación de pérdidas y régimen térmico.
  - **Prelaboratorio 7:** Asociación y acoplamiento en paralelo de dos unidades ($T_a$ y $T_b$), verificación de polaridad y tensiones, corriente circulatoria en vacío y repartición de demanda bajo carga.

---

## 2. Descripción del Trabajo Realizado

Se ha creado y enriquecido el documento completo del **Prelaboratorio 7**, incorporando diagramas de conexiones específicos para cada fase del procedimiento experimental:

### Estructura modular del entregable (`entregables/prelaboratorios/prelab-7/`)

- **`main.tex`:** Preámbulo completo para compilación en pdflatex (`article` 12pt a4paper, `circuitikz`, etc.).
- **`portada.tex`:** Plantilla institucional UCV con datos del estudiante.
- **`introduccion.tex`:** Prosa continua condensada con objetivo general y 6 objetivos específicos.
- **`marco_teorico.tex`:** Fundamentos teóricos, condiciones de acoplamiento, deducciones de $\Delta E_2$, corriente circulatoria y repartición de potencia.
  - **Figura 1:** Esquema general adaptado de la guía (`images/conexion-en-paralelo-de-transformadores.png`).
  - **Figura 2:** Circuito equivalente conjunto referido al devanado secundario con polaridad corregida (+ con +, - con -).
- **`procedimiento.tex`:** Procedimiento experimental completo con diagramas de conexiones para cada ensayo:
  - **Figura 3 (Fase 1, polaridad $T_b$):** Diagrama de conexiones extraído directamente del Prelaboratorio Nº 4 (`images/determinacion-de-la-polaridad.png`).
  - **Figura 4 (Fase 1, cortocircuito $T_b$):** Diagrama de conexiones con VARIAC e instrumentos extraído del Prelaboratorio Nº 4 (`images/prueba-cortocircuito.png`).
  - **Figura 5 (Fase 2, comprobación previa de tensiones):** Esquema CircuiTikZ adaptado con la disposición estética y estructural de la Figura 1 original (bobinas con núcleos ferromagnéticos, transformadores $T_a$ y $T_b$, relaciones $a_{Ta}:1$ y $a_{Tb}:1$, puntos de polaridad $\bullet$, corrientes $I_{a1}, I_{b1}, I_{a2}, I_{b2}, I_L$, barras comunes y carga $Z_{carga}$), con polaridad estrictamente corregida (+ con +, - con -), voltímetros ($V_a, V_b$) conectados a los bornes secundarios de cada unidad, interruptor de carga $SW_1$ de cuchilla abierto (con bornes $o-o$ y cuchilla inclinada a $30^\circ$) ubicado a la derecha del nodo positivo en serie con $Z_{carga}$, interruptor de acoplamiento $SW_2$ abierto de cuchilla (bornes $o-o$ y cuchilla inclinada a $30^\circ$) y medición de la diferencia de potencial $\Delta E_2$ directamente entre bornes positivos homólogos de ambos secundarios.
  - **Figura 6 (Fase 3, ensayo en vacío):** Esquema CircuiTikZ adaptado con la arquitectura estética de la Figura 5 (núcleos verticales, relaciones $a_{Ta}:1$ y $a_{Tb}:1$, marcas $\bullet$, corrientes primarias $I_{a1}, I_{b1}$): voltímetros individuales ($V_a, V_b$) en bornes secundarios, amperímetros ($A_a, A_b$) con flecha de corriente $I_{circ}$ en tramo de conductor separado para máxima legibilidad, vatímetros individuales ($W_a, W_b$), acoplamiento estricto (+ con +, - con -) con $SW_2$ cerrado (cuchilla dispuesta horizontalmente en paralelo/colineal con la línea de conexión entre bornes $o-o$, eliminando cualquier trazo cruzado), voltímetro de barra secundaria $V_2$ e interruptor de carga $SW_1$ abierto de cuchilla (bornes $o-o$ e inclinación a $30^\circ$) hacia bornes aislados ($I_L = 0$).
  - **Figura 7 (Fase 4, ensayo bajo carga):** Esquema CircuiTikZ adaptado con la misma arquitectura estética de las Figuras 5 y 6: transformadores $T_a$ y $T_b$ con núcleos verticales, voltímetros ($V_a, V_b$) en bornes secundarios, amperímetros ($A_a, A_b$) con flechas $I_{a2}, I_{b2}$ en conductores independientes y vatímetros ($W_a, W_b$) en cada secundario; acoplamiento paralelo concordante (+ con +, - con -) con $SW_2$ cerrado (cuchilla horizontal entre bornes $o-o$ colineal con el conductor); interruptor de carga $SW_1$ cerrado (cuchilla horizontal entre bornes $o-o$ colineal con el conductor) y dispuesto en serie tras el nodo positivo, seguido por el amperímetro total $A_L$ ($I_L$), vatímetro total $W_L$, voltímetro de carga $V_2$ y banco de carga resistiva variable $R_L$.
- **`procedimiento.tex`:** Procedimiento experimental completo con diagramas de conexiones para cada ensayo (Fases 1 a 4), eliminada la subsección 5.5 de advertencias y ajustadas las referencias a cuadros.
- **`tablas.tex`:** Sección 6 reestructurada con 6 cuadros de registro experimental:
  - **Cuadro 1:** Vaciado de datos para llenado manual de datos de placa.
  - Subsección 6.2 antigua y Cuadros 2, 3 y 4 eliminados.
  - **Cuadro 3 (antiguo 6):** Eliminadas las 2 últimas filas de verificación cualitativa.
  - **Cuadro 5:** Vaciada la primera columna para registro libre en los escalones de carga.
  - Inicio de sección con `\clearpage` para aislamiento limpio.
- **`main.tex`:** Inserción de `\clearpage` y `\addcontentsline` antes de `\begin{thebibliography}{99}` para garantizar que todas las referencias bibliográficas queden agrupadas juntas en la página final del documento, sin superposición de cuadros flotantes.

---

## 3. Verificación de Compilación

- Compilación ejecutada mediante `scripts/compile-latex.sh main.tex -interaction=nonstopmode` (2 pasadas).
- Resultado:
  - Tamaño final de `main.pdf`: 438.131 bytes.
  - Número de páginas: **23 páginas A4**.
  - Errores en `main.log`: 0 errores.
  - Advertencias en `main.log`: 0 advertencias.
  - Referencias sin resolver (`??`): 0.
- Ejecución de `./init.sh` en el repositorio: Código de salida 0 (todo verde).
