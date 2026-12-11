# Resumen de Implementación — Prelaboratorio 5 (`prelab_5`)

**Proyecto:** `maquinas-electricas-i`  
**Feature:** `prelab_5` — Prelaboratorio 5: Transformador Monofásico. Comportamiento  
**Fecha:** 30 de agosto de 2026  
**Autor:** Agente Implementador  

---

## 1. Descripción del Trabajo Realizado

Se ha completado la creación e implementación del **Prelaboratorio 5** para la asignatura *Máquinas Eléctricas I*, abordando en profundidad el comportamiento dinámico y en régimen permanente del transformador monofásico al alimentar cargas lineales (resistivas puras) y no lineales (rectificador monofásico no controlado de onda completa con carga inductiva R-L y filtro capacitivo R-C).

### Estructura del Documento

El entregable fue organizado modularmente en LaTeX en el directorio `maquinas-electricas-i/entregables/prelaboratorios/prelab-5/`:

- **`main.tex`**: Documento principal con preámbulo, paquetes necesarios (`circuitikz`, `amsmath`, `siunitx`, `tabularx`, `hyperref`, etc.), índice y bibliografía con fuentes especializadas (ANSI/IEEE C57.12.91-2001, COVENIN 3172-95, COVENIN 536-94, Chapman, MIT Staff, Ras, ANSI/IEEE C57.110-2008).
- **`portada.tex`**: Portada institucional de la Universidad Central de Venezuela, Facultad de Ingeniería, Escuela de Ingeniería Eléctrica, Departamento de Potencia.
- **`introduccion.tex`**: Introducción y objetivos general y específicos enfocados en la caracterización bajo carga lineal y no lineal.
- **`marco_teorico.tex`**: Desarrollo teórico completo:
  - Circuito equivalente simplificado referido al secundario.
  - Predeterminación analítica de la característica $V_2 = f(I_2)$ para carga resistiva pura.
  - Formulación de Regulación de Tensión ($\%VR$) y Rendimiento ($\eta$).
  - Análisis de rectificadores monofásicos de onda completa con carga R-L y R-C ($300\,\mu\text{F} \parallel 33\,\Omega$).
  - Teoría de potencia no senoidal: $P$, $S$, Factor de Potencia Total ($\text{FP}$), Factor de Desplazamiento ($\text{DF}_{despl}$), Factor de Distorsión ($\text{DF}_{dist}$) y Distorsión Armónica Total ($\text{THD}_I$).
  - Criterios de dimensionamiento y Factor K (ANSI/IEEE C57.110).
- **`procedimiento.tex`**: Lista de instrumentos/equipos y procedimiento experimental paso a paso para la caracterización de carga lineal, rectificador R-L y rectificador R-C con filtro capacitivo.
- **`tablas.tex`**: Tablas de registro de datos (predeterminación teórica, ensayos experimentales lineal, rectificador R-L, rectificador R-C, cuadro comparativo) y respuestas razonadas a las interrogantes preparatorias.

---

## 2. Verificación

1. **Compilación LaTeX:**  
   Se compiló el documento mediante el comando apto para WSL (filtrando el PATH de `/mnt/c/`):
   ```bash
   PATH=$(echo "$PATH" | tr ':' '\n' | grep -v '/mnt/c/' | tr '\n' ':') pdflatex main.tex
   ```
   La compilación generó exitosamente `main.pdf` de 15 páginas sin advertencias ni errores de sintaxis.

2. **Verificación Global:**  
   Se ejecutó `./init.sh` en la raíz del repositorio obteniendo estado `[OK]` y verde completo en las verificaciones del entorno y archivos.

---

## 3. Estado de la Feature

- **Feature ID:** 10 (`prelab_5`)
- **Estado actual:** `in_progress` (listo para revisión del líder/revisor).
- **Archivos generados:**
  - `maquinas-electricas-i/entregables/prelaboratorios/prelab-5/main.tex`
  - `maquinas-electricas-i/entregables/prelaboratorios/prelab-5/portada.tex`
  - `maquinas-electricas-i/entregables/prelaboratorios/prelab-5/introduccion.tex`
  - `maquinas-electricas-i/entregables/prelaboratorios/prelab-5/marco_teorico.tex`
  - `maquinas-electricas-i/entregables/prelaboratorios/prelab-5/procedimiento.tex`
  - `maquinas-electricas-i/entregables/prelaboratorios/prelab-5/tablas.tex`
  - `maquinas-electricas-i/entregables/prelaboratorios/prelab-5/main.pdf`
