# Arquitectura del Repositorio

> Define qué significa "hacer un buen trabajo". Los agentes revisores evalúan
> código contra este archivo. Si no está aquí, no es un requisito.

## Estructura general

```
universidad/
├── semestres/                  # Fuente única de verdad de períodos y materias
│   ├── README.md               # Índice de períodos y proyectos
│   ├── 2025-3/                 # Materias 2025-3
│   ├── 2026-1/                 # Materias 2026-1
│   ├── 2027-1/                 # Materias 2027-1 (actual)
│   └── anteriores/             # Recursos de materias previas
├── proyectos/                  # Proyectos transversales (servicio, pendulo-invertido, micromouse)
├── documentos/                 # Programas, pensum, reglamentos y lineamientos de TEG
├── plantillas/                 # Plantillas LaTeX reutilizables (tarea, prelaboratorio, informe)
├── docs/                       # Documentación del harness (arquitectura, convenciones, verificación)
├── progress/                   # Bitácora de sesiones global
├── scripts/                    # Scripts de soporte (compilación LaTeX)
├── .opencode/                  # Configuración de opencode (agentes, skills)
├── opencode.json               # Configuración principal de opencode
├── AGENTS.md                   # Mapa de navegación para agentes
├── CHECKPOINTS.md              # Criterios de "estado final correcto"
└── init.sh                     # Verificación ejecutable del entorno
```

## Lenguajes y build systems

| Lenguaje | Build / test |
|----------|--------------|
| Python | `pytest`, `flake8` |
| C (ESP-IDF) | PlatformIO (`pio run`) |
| LaTeX | `pdflatex` + `biber` (plantillas en `plantillas/`) |

## Principios de diseño

1. **Una feature a la vez.** Cada `feature_list.json` por proyecto define el
   alcance. Nunca trabajar en dos features simultáneas.
2. **Estado en disco, no en chat.** `progress/` y `feature_list.json` son la
   fuente de verdad. Los agentes escriben resultados en archivos, no en chat.
3. **Verificación ejecutable.** `init.sh` corre tests reales. No confiar en lo
   que el agente "dice" que funciona.
4. **Sin dependencias innecesarias.** Cada proyecto usa solo lo que necesita.
   No introducir librerías sin documentar la razón.
5. **Todo en español.** READMEs, comentarios, nombres de variables, documentos.

## Principio de capas (aplica a proyectos Python)

```
CLI / interfaz  →  lógica de dominio  →  persistencia
     │                   │                     │
  cli.py            proyecto.py          storage.py
```

Para proyectos LaTeX: `portada → resumen → introducción → marco teórico →
instrumentos → metodología → resultados → cálculos → conclusiones → anexos`.

Para proyectos C/ESP-IDF: librerías modulares en `lib/`, ejemplos en
directorios `NN_Nombre_Demo/`, aplicación principal en `src/`.

## Proyectos y submódulos

- `proyectos/micromouse/` y `semestres/2026-1/maquinas-electricas-i/entregables/informes/` son submódulos → `git submodule update --init --recursive` después de clonar.
- `control-pendulo/` es un proyecto PlatformIO dentro de `semestres/2025-3/sistemas-de-control-ii/`.

## Organización por semestres

La fuente única de verdad de los períodos académicos, materias y proyectos vive en `semestres/README.md` y en los resúmenes `semestres/<periodo>.md`. Cada proyecto mantiene además el campo `"semester"` en su `feature_list.json`.

### Delegation Harness

El líder evalúa cada tarea contra la matriz de delegación 
(ver `docs/delegation.md`). Solo hace inline cambios triviales 
(1-2 archivos, metadata, docs). Para todo lo demás, delega a subagentes 
especializados.
