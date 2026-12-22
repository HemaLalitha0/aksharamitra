# AksharaMitra (అక్షరమిత్ర) — Hostinger KVM4 Production Deployment Runbook

**Target Infrastructure (Verified from Repo Manifests):**
- **Provider / Server:** Hostinger KVM4 — Ubuntu 24.04.5
- **Host Application Directory:** `/opt/shrtrinity/aksharamitra`
- **Container Name:** `shr_aksharamitra_app`
- **Host Port Mapping:** `127.0.0.1:8510` → container `8501`
- **Primary Domain:** `https://aksharamitra.shrtrinity.io` (secondary alias `aksharamitra.shrtrinity.com` in Nginx)
- **Voicebox Service:** `http://shr_voicebox_api:17493` (namespaced `VOICEBOX_APP_NAMESPACE=aksharamitra`)
- **Database Path (Persistent):** `/opt/shrtrinity/aksharamitra/data/auth_users.db` (SQLite WAL mode, hardened `0700` dir / `0600` file)

> **Safety Guarantee:** This runbook never touches MockMate, FinPilot AI, unrelated containers, DNS records, or SSL certificates. Never overwrite or delete `/opt/shrtrinity/aksharamitra/data/auth_users.db`.

---

## 1. Required Environment Variables & Secrets

Copy templates on the VPS (**never commit real secrets to Git**):
```bash
cd /opt/shrtrinity/aksharamitra
cp .env.example .env
cp secrets.yaml.example secrets.yaml
chmod 600 .env secrets.yaml
```

Required / Recommended values:
| Key | Required | Purpose |
|---|---|---|
| `AKSHARA_ALLOW_GUEST_PREVIEW` | **MUST be `0`** | Disables `?guest=1` preview bypass in production |
| `SHR_AUTH_DB_PATH` | Yes | `/app/data/auth_users.db` |
| `VOICEBOX_API_URL` | Yes (for cloned TTS) | `http://shr_voicebox_api:17493` |
| `VOICEBOX_APP_NAMESPACE` | Yes | `aksharamitra` |
| `AKSHARA_TEACHER_VERIFY_CODE` | Recommended | Strong operator-chosen teacher verification code |
| `GROQ_API_KEY` | Optional / STT & LLM | Cloud Whisper STT + custom passage generation |
| `GEMINI_API_KEY` / `OPENAI_API_KEY` | Optional fallback | Secondary LLM providers |
| `oauth.google.aksharamitra.*` | Optional | Google OAuth (`redirect_uri: https://aksharamitra.shrtrinity.io/`) |
| `smtp.*` | Optional | Forgot-password email delivery |

### Canonical Voicebox Cloned Voice IDs (Do NOT Modify)
| Companion | Module Assignment | Canonical Profile ID |
|---|---|---|
| **Manideep** | Reading Assessment & Spelling | `m7112026-b84e-4e89-a29d-manideepvoice01` |
| **Hema** | Stories | `h7112026-b84e-4e89-a29d-hemavoice01` |
| **Sushma** | Aksharamala & Phonics | `s8dz6e36-b84e-4e89-a29d-sushmavoice01` *(verified in `voicebox_client.py:49`)* |
| **Chirag** | Music & Rhymes | `c7112026-b84e-4e89-a29d-chiragvoice01` |

---

## 2. Pre-Deployment Database Backup (Run Before Every Update)

```bash
cd /opt/shrtrinity/aksharamitra
chmod +x deploy/backup_aksharamitra_db.sh deploy/deploy_aksharamitra.sh
./deploy/backup_aksharamitra_db.sh /opt/shrtrinity/aksharamitra/data/auth_users.db /opt/shrtrinity/backups/aksharamitra 14
```
This script uses atomic `sqlite3 .backup`, verifies `PRAGMA integrity_check;`, compresses with `gzip -9`, writes a `.sha256` checksum, and enforces 14-day retention.

---

## 3. Deploy / Update Command (After Explicit Approval)

```bash
cd /opt/shrtrinity/aksharamitra
git pull --ff-only origin main
bash deploy/deploy_aksharamitra.sh
```

What `deploy/deploy_aksharamitra.sh` performs:
1. Checks RAM, disk space, and confirms port `8510` is free or owned by `shr_aksharamitra_app`.
2. Ensures `data/` (`0700`), `kb_cache/`, `pdfs/`, `.streamlit/`, and `data/auth_users.db` (`0600`) exist (non-destructive).
3. Runs `docker compose up -d --build`.
4. Polls `http://127.0.0.1:8510/_stcore/health` until healthy.
5. Prints final container status.

*(Nginx config lives at `deploy/nginx_aksharamitra.conf` → `/etc/nginx/sites-available/aksharamitra.conf`; only run `sudo nginx -t && sudo systemctl reload nginx` if Nginx config changed.)*

---

## 4. Database Migration & Persistence Notes

- Tables and indexes are created idempotently on startup (`auth_guard.init_auth_tables()`, `aksharamitra_engine.init_db()`, WAL mode enabled).
- **Never delete or replace `./data/`, `./kb_cache/`, or `./pdfs/`.**
- Verify persistence across restarts:
  ```bash
  docker compose restart aksharamitra
  curl -fsS http://127.0.0.1:8510/_stcore/health
  ```

---

## 5. Post-Deployment Verification Commands

```bash
# Container health & recent logs
docker ps --filter "name=shr_aksharamitra_app"
docker compose logs --tail=60 aksharamitra

# Localhost & HTTPS health checks
curl -fsS http://127.0.0.1:8510/_stcore/health
curl -I https://aksharamitra.shrtrinity.io/

# Verify Voicebox reachability (from host or container)
docker exec shr_aksharamitra_app curl -fsS --max-time 5 http://shr_voicebox_api:17493/health || echo "Voicebox unreachable"
```

Verify critical journeys manually on `https://aksharamitra.shrtrinity.io`:
1. Sign up / Login / Wrong password rejection / Logout
2. Homepage (`student_dashboard`) — single-row pill header, Style 5 two-tone calligraphy, animations, footer
3. Pre-Primary, Nursery, LKG–Class 2, Classes 3–5, Classes 6–8, Classes 9–10 dashboards
4. Telugu & English toggle across UI, reading topics, and audio
5. Reading Assessment mic recording, scoring, and weak-word practice queue
6. Teacher & Parent dashboards (verify strict data isolation)
7. Check `docker exec shr_aksharamitra_app ls -la /app/data/auth_users.db`

---

## 6. Rollback Procedure

```bash
cd /opt/shrtrinity/aksharamitra
# 1. Inspect recent commits and roll back source code (non-destructive)
git log -n 5 --oneline
git checkout <PREVIOUS_GOOD_COMMIT>

# 2. Rebuild & restart container (persistent ./data/ volume stays untouched)
docker compose up -d --build

# 3. Verify health
curl -fsS http://127.0.0.1:8510/_stcore/health
```

If a database restore is ever explicitly authorized:
```bash
docker compose stop aksharamitra
gunzip -c /opt/shrtrinity/backups/aksharamitra/auth_users_<TIMESTAMP>.db.gz > /opt/shrtrinity/aksharamitra/data/auth_users.db.restore
sqlite3 /opt/shrtrinity/aksharamitra/data/auth_users.db.restore "PRAGMA integrity_check;"
mv /opt/shrtrinity/aksharamitra/data/auth_users.db.restore /opt/shrtrinity/aksharamitra/data/auth_users.db
chmod 600 /opt/shrtrinity/aksharamitra/data/auth_users.db && chown 1000:1000 /opt/shrtrinity/aksharamitra/data/auth_users.db
docker compose start aksharamitra
```

---

## 7. Quick Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: akshara_class_dashboard_ui` | Outdated container mounts | Verify `docker-compose.yml` mounts all `akshara_*.py` files and run `docker compose up -d --build` |
| `Error 400: redirect_uri_mismatch` | OAuth redirect URI mismatch | Match Google Cloud Console Authorized Redirect URI to `https://aksharamitra.shrtrinity.io/` |
| Voicebox audio unavailable | `shr_voicebox_api` stopped/unreachable | Check `docker ps \| grep voicebox` and `VOICEBOX_API_URL` |
| Port `8510` conflict | Another service bound to `8510` | Check `ss -tulpn \| grep 8510` before starting |
| Audio upload > 1 MB fails | Missing Nginx upload location | Confirm `location /_stcore/upload_file` with `client_max_body_size 50M;` in `nginx_aksharamitra.conf` |
