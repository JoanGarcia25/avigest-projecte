#!/usr/bin/env bash
# ==============================================================================
# AviGest S.L. — Script d'Automatització de Baixa de Granges (Requeriment R1 / 4.7)
# Fitxer: scripts/automatitzacio-granges/baixa_granja.sh
# Ús: ./baixa_granja.sh -g <id_granja> [--hard]
#   Per defecte fa baixa lògica (actiu=0 a BD). Amb --hard fa esborrat dur.
# ==============================================================================

set -euo pipefail

ID_GRANJA=""
HARD_DELETE=false

while [[ $# -gt 0 ]]; do
    case "$1" in
        -g) ID_GRANJA="$2"; shift 2 ;;
        --hard) HARD_DELETE=true; shift ;;
        *) echo "Ús: $0 -g <id_granja> [--hard]"; exit 1 ;;
    esac
done

if [[ -z "${ID_GRANJA}" || ! "${ID_GRANJA}" =~ ^[0-9]+$ ]]; then
    echo "[ERROR] Cal especificar un id_granja numèric vàlid (-g)." >&2
    exit 1
fi

DB_HOST="${DB_HOST:-127.0.0.1}"
DB_PORT="${DB_PORT:-3306}"
DB_USER="${DB_USER:-avigest_admin}"
DB_NAME="${DB_NAME:-avigest_db}"

if [[ "${HARD_DELETE}" == "true" ]]; then
    echo "[AVÍS] Executant baixa DURA de la granja #${ID_GRANJA}..."
    mariadb -h "${DB_HOST}" -P "${DB_PORT}" -u "${DB_USER}" "${DB_NAME}" -e \
        "DELETE FROM granges WHERE id_granja = ${ID_GRANJA};"
    echo "[OK] Granja #${ID_GRANJA} eliminada definitivament de MariaDB."
else
    echo "[INFO] Executant baixa LÒGICA (actiu=0) de la granja #${ID_GRANJA}..."
    mariadb -h "${DB_HOST}" -P "${DB_PORT}" -u "${DB_USER}" "${DB_NAME}" -e \
        "UPDATE granges SET actiu = FALSE WHERE id_granja = ${ID_GRANJA};"
    echo "[OK] Granja #${ID_GRANJA} desactivada (històric preservat)."
fi
