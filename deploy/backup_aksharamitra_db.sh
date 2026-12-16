#!/usr/bin/env bash
set -euo pipefail
DB_PATH="${1:-/opt/shrtrinity/aksharamitra/data/auth_users.db}"
BACKUP_DIR="${2:-/opt/shrtrinity/backups/aksharamitra}"
RETENTION_DAYS="${3:-14}"
TS="$(date -u +%Y%m%dT%H%M%SZ)"
mkdir -p "${BACKUP_DIR}"
chmod 700 "${BACKUP_DIR}"
RAW_OUT="${BACKUP_DIR}/auth_users_${TS}.db"
GZ_OUT="${RAW_OUT}.gz"
SHA_OUT="${GZ_OUT}.sha256"
python3 - "${DB_PATH}" "${RAW_OUT}" <<'PYEOF'
import sqlite3, sys
src = sqlite3.connect(sys.argv[1], timeout=15.0)
dst = sqlite3.connect(sys.argv[2], timeout=15.0)
src.backup(dst)
src.close()
chk = dst.execute("PRAGMA integrity_check").fetchone()[0]
dst.close()
if chk != "ok":
    raise SystemExit(f"integrity_check failed: {chk}")
PYEOF
chmod 600 "${RAW_OUT}"
gzip -9 "${RAW_OUT}"
chmod 600 "${GZ_OUT}"
sha256sum "${GZ_OUT}" > "${SHA_OUT}"
chmod 600 "${SHA_OUT}"
find "${BACKUP_DIR}" -type f \( -name "auth_users_*.db.gz" -o -name "auth_users_*.db.gz.sha256" \) -mtime "+${RETENTION_DAYS}" -delete
echo "[OK] Backup created & verified: ${GZ_OUT} ($(stat -c%s "${GZ_OUT}") bytes)"
