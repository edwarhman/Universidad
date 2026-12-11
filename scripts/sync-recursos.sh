#!/usr/bin/env bash
# sync-recursos.sh — Sincroniza las carpetas recursos/ con Google Drive vía rclone
#
# Uso:
#   ./scripts/sync-recursos.sh status   # Verifica rclone y el remoto configurado
#   ./scripts/sync-recursos.sh push     # Sube recursos/ locales -> Google Drive (sin borrar en Drive)
#   ./scripts/sync-recursos.sh pull     # Baja recursos/ de Google Drive -> local (sin borrar local)
#   ./scripts/sync-recursos.sh check    # Compara local vs Google Drive sin copiar nada
#
# Variables opcionales:
#   RCLONE_REMOTE  Nombre del remoto en rclone (default: gdrive)
#   RCLONE_DIR     Carpeta destino en Drive    (default: Universidad-Recursos)

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REMOTE="${RCLONE_REMOTE:-gdrive}"
REMOTE_DIR="${RCLONE_DIR:-Universidad-Recursos}"
TARGET="${REMOTE}:${REMOTE_DIR}"

FILTERS=(
  --filter "- .git/**"
  --filter "- .venv/**"
  --filter "- **/.~lock.*"
  --filter "- **/recursos/.gitkeep"
  --filter "- **/recursos/README.md"
  --filter "+ **/recursos/**"
  --filter "- **"
)

check_rclone() {
  if ! command -v rclone >/dev/null 2>&1; then
    echo "[ERROR] rclone no está instalado. Instálalo con: sudo pacman -S rclone"
    exit 1
  fi
  if ! rclone listremotes | grep -qx "${REMOTE}:"; then
    echo "[ERROR] No existe el remoto '${REMOTE}:' en rclone."
    echo "Configúralo con: rclone config"
    echo "  -> New remote -> name: ${REMOTE} -> storage: drive (Google Drive)"
    exit 1
  fi
}

cmd="${1:-help}"
case "$cmd" in
  status)
    check_rclone
    echo "[OK] rclone -> $(rclone version | head -1)"
    echo "[OK] Remoto configurado: ${TARGET}"
    echo "Tamaño local en recursos/:"
    du -shc "$REPO_ROOT"/semestres/*/*/recursos "$REPO_ROOT"/proyectos/*/recursos 2>/dev/null | tail -1
    ;;
  push)
    check_rclone
    echo "[sync-recursos] Subiendo recursos/ -> ${TARGET} ..."
    rclone copy "$REPO_ROOT" "$TARGET" "${FILTERS[@]}" --progress --transfers 4
    echo "[OK] Subida completada."
    ;;
  pull)
    check_rclone
    echo "[sync-recursos] Descargando ${TARGET} -> local ..."
    rclone copy "$TARGET" "$REPO_ROOT" "${FILTERS[@]}" --progress --transfers 4
    echo "[OK] Descarga completada."
    ;;
  check)
    check_rclone
    echo "[sync-recursos] Comparando local vs ${TARGET} ..."
    rclone check "$REPO_ROOT" "$TARGET" "${FILTERS[@]}"
    ;;
  *)
    echo "Uso: $0 {status|push|pull|check}"
    exit 1
    ;;
esac
