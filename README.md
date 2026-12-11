# Universidad — Repositorio de Trabajo

Repositorio central para materias, proyectos, tareas, informes, prelaboratorios y parciales de Ingeniería Eléctrica en la Universidad Central de Venezuela (UCV).

## Estructura

| Carpeta | Contenido |
|---|---|
| `semestres/` | Materias agrupadas por período (`2025-3/`, `2026-1/`, `2027-1/`, `anteriores/`), horarios y resúmenes. Ver [semestres/README.md](semestres/README.md) |
| `proyectos/` | Proyectos transversales (`servicio/`, `pendulo-invertido/`, `micromouse/`) |
| `documentos/` | Programas de asignaturas, pensum, reglamentos y lineamientos de TEG |
| `plantillas/` | Plantillas LaTeX reutilizables con formato UCV (`tarea/`, `prelaboratorio/`, `informe/`) |
| `docs/` | Arquitectura, convenciones y verificación del repositorio |
| `progress/` | Bitácora global de sesiones (`current.md`, `history.md`) |
| `scripts/` | Utilidades de compilación y automatización |

## Convenciones

- **Fuente única de materias:** el listado actualizado de períodos, materias y proyectos vive en [semestres/README.md](semestres/README.md).
- **Nombres:** `kebab-case` sin espacios ni tildes para carpetas de materias y entregables.
- **Seguimiento:** cada materia/proyecto tiene `feature_list.json` (`pending`, `in_progress`, `awaiting_review`, `done`, `blocked`) y se trabaja **una feature a la vez**.
- **LaTeX:** usar las bases en `plantillas/` para mantener el formato estándar UCV.

## Recursos pesados (Google Drive + `rclone`)

Los libros y PDFs dentro de `**/recursos/` están excluidos de Git y se sincronizan aparte con Google Drive mediante [scripts/sync-recursos.sh](scripts/sync-recursos.sh):

```bash
./scripts/sync-recursos.sh status   # Verificar configuración de rclone
./scripts/sync-recursos.sh push     # Subir recursos/ locales -> Google Drive
./scripts/sync-recursos.sh pull     # Descargar recursos/ desde Google Drive
./scripts/sync-recursos.sh check    # Comparar local vs Google Drive
```

## Verificación

Ejecutar `./init.sh` para validar el entorno y todos los `feature_list.json`.
