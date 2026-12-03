#!/usr/bin/env bash
# Ejecuta las pruebas del framework y abre el reporte HTML al terminar.
#
# Uso:
#   ./run_tests.sh              # todas las pruebas (UI + API)
#   ./run_tests.sh ui           # solo UI
#   ./run_tests.sh api          # solo API
#   ./run_tests.sh negativo     # solo escenarios negativos
#   ./run_tests.sh todo --headless   # sin abrir ventanas de Chrome
#
# Cualquier argumento extra se pasa a pytest, por ejemplo:
#   ./run_tests.sh ui -k login

set -uo pipefail
cd "$(dirname "$0")"

# 1. Entorno virtual: lo crea e instala dependencias si no existe
if [ ! -d ".venv" ]; then
    echo ">> Creando entorno virtual e instalando dependencias..."
    python3 -m venv .venv
    .venv/bin/pip install -q -r requirements.txt
fi
source .venv/bin/activate

# 2. Qué conjunto de pruebas correr
SUITE="${1:-todo}"
[ $# -gt 0 ] && shift
case "$SUITE" in
    ui|api|negativo) MARKER=(-m "$SUITE") ;;
    todo)            MARKER=() ;;
    *) echo "Opción inválida: $SUITE (usar: todo | ui | api | negativo)"; exit 2 ;;
esac

# 3. Modo headless opcional
EXTRA=()
for arg in "$@"; do
    if [ "$arg" = "--headless" ]; then
        export HEADLESS=1
    else
        EXTRA+=("$arg")
    fi
done

# 4. Limpiar reportes anteriores (se conserva reports/.gitkeep)
rm -rf reports/screenshots reports/reporte.html reports/ejecucion.log

echo ">> Ejecutando pruebas: $SUITE ${HEADLESS:+(headless)}"
pytest "${MARKER[@]}" "${EXTRA[@]}"
RESULTADO=$?

# 5. Resumen y apertura del reporte
echo
echo ">> Reporte HTML: reports/reporte.html"
echo ">> Log:          reports/ejecucion.log"
[ -d reports/screenshots ] && echo ">> Capturas:     reports/screenshots/"
command -v xdg-open >/dev/null && xdg-open reports/reporte.html >/dev/null 2>&1 &

exit $RESULTADO
