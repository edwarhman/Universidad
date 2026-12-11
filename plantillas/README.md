# Plantillas LaTeX — UCV (Ingeniería Eléctrica)

Plantillas base reutilizables para los entregables del repositorio.

## Plantillas disponibles

| Plantilla | Uso | Archivos |
|-----------|-----|----------|
| `tarea/` | Tareas, ejercicios resueltos y entregas cortas | `main.tex` |
| `prelaboratorio/` | Prelaboratorios con portada UCV, índice y tablas | `main.tex`, `portada.tex` |
| `informe/` | Informes de laboratorio completos (estructura estándar UCV) | `main.tex`, `portada.tex` |

## Cómo usar

1. Copia la carpeta de la plantilla dentro de `entregables/<tipo>/<nombre>/` de la materia:
   ```bash
   cp -r plantillas/prelaboratorio semestres/2027-1/laboratorio-de-maquinas/entregables/prelaboratorios/prelab-1
   ```
2. Reemplaza los campos marcados con `[...]` en `portada.tex` y `main.tex`.
3. Compila con `pdflatex` (dos pasadas para actualizar el índice):
   ```bash
   pdflatex -interaction=nonstopmode main.tex
   pdflatex -interaction=nonstopmode main.tex
   ```
