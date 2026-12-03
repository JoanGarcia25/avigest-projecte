#!/usr/bin/env bash
# ==============================================================================
# AviGest S.L. — Prova automàtica d'alta i baixa de granja (Bloc 2.10)
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "[TEST 1/3] Executant alta_granja.sh en mode prova..."
"${SCRIPT_DIR}/alta_granja.sh" -c 1 -n "Granja Test Auto" -u "gestor_test_auto" -k 2

echo "[TEST 2/3] Verificant registre a MariaDB..."
ID_TEST=$(mariadb -u "${DB_USER:-avigest_admin}" -N -e \
    "SELECT id_granja FROM avigest_db.granges WHERE nom_granja='Granja Test Auto' ORDER BY id_granja DESC LIMIT 1;")

if [[ -z "${ID_TEST}" ]]; then
    echo "[ERROR] No s'ha trobat la granja de prova a MariaDB." >&2
    exit 1
fi
echo "[OK] Granja de prova trobada amb ID=${ID_TEST}."

echo "[TEST 3/3] Executant baixa_granja.sh (baixa lògica i neteja)..."
"${SCRIPT_DIR}/baixa_granja.sh" -g "${ID_TEST}"
echo "[OK] Prova d'alta i baixa completada."
