"""
AksharaMitra — Stage 6 Security, Performance, Reliability & Scalability Verification Suite
Benchmarks 50 concurrent mixed reader/writer sessions on WAL-hardened SQLite,
verifies composite indexes, session pruning, online backup integrity, and security manifests.
"""
from __future__ import annotations

import concurrent.futures
import os
import sqlite3
import statistics
import tempfile
import time

_fd, _tmp_db = tempfile.mkstemp(prefix="akshara_stage6_", suffix=".db")
os.close(_fd)
os.environ["SHR_AUTH_DB_PATH"] = _tmp_db

import auth_guard
import aksharamitra_engine as eng

REPO = os.path.dirname(os.path.abspath(__file__))


def cleanup(extra_paths=()):
    for base in (_tmp_db, *extra_paths):
        for ext in ("", "-wal", "-shm"):
            p = base + ext
            if os.path.exists(p):
                try:
                    os.remove(p)
                except Exception:
                    pass


def main():
    auth_guard.init_auth_tables()

    # 1. Verify WAL mode + all 5 composite performance indexes
    conn = auth_guard.get_db_connection()
    jm = conn.execute("PRAGMA journal_mode").fetchone()[0]
    assert str(jm).lower() == "wal", f"Expected WAL journal_mode, got {jm}"
    idxs = {
        r[0]
        for r in conn.execute("SELECT name FROM sqlite_master WHERE type='index'").fetchall()
    }
    conn.close()
    expected_idxs = {
        "idx_assessments_student_grade_lang",
        "idx_enrollments_teacher_status",
        "idx_sessions_exp_revoked",
        "idx_activities_student_mod",
        "idx_tpq_student_lang_status",
    }
    missing = expected_idxs - idxs
    assert not missing, f"Missing composite indexes: {missing}"
    print("[PASS] 1. SQLite WAL mode active and all 5 composite performance indexes created")

    # 2. 50-thread concurrent mixed classroom load benchmark (25 writers + 25 readers)
    eval_template = eng.align_and_evaluate_reading(
        "The bright sun shines warmly over the green meadow",
        "The bright sun shines warmly over the green meadow",
        duration_sec=10.0,
        language="English",
        class_level="Class 4",
    )

    def _writer(i: int) -> float:
        t0 = time.perf_counter()
        sid = f"USR-LOAD-{i:02d}"
        eng.save_reading_assessment_to_db(
            sid, f"Student {i}", "Class 4", "English", "Intermediate",
            f"Passage {i}", "The bright sun shines warmly over the green meadow",
            eval_template, user_email=f"s{i}@shrtrinity.com", assessment_method="microphone",
        )
        return (time.perf_counter() - t0) * 1000.0

    def _reader(i: int) -> float:
        t0 = time.perf_counter()
        sid = f"USR-LOAD-{i % 25:02d}"
        eng.get_student_assessment_history(sid, limit=10)
        eng.get_student_dashboard_summary(sid)
        return (time.perf_counter() - t0) * 1000.0

    t_all0 = time.perf_counter()
    writer_ms = []
    reader_ms = []
    errors = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as ex:
        futs = []
        for i in range(25):
            futs.append(("w", ex.submit(_writer, i)))
            futs.append(("r", ex.submit(_reader, i)))
        for kind, fut in futs:
            try:
                ms = fut.result()
                (writer_ms if kind == "w" else reader_ms).append(ms)
            except Exception as exc:
                errors.append(f"{kind}: {exc}")
    total_wall_ms = (time.perf_counter() - t_all0) * 1000.0

    assert len(errors) == 0, f"Concurrent errors occurred: {errors[:5]}"
    w_p50 = round(statistics.median(writer_ms), 1)
    w_p95 = round(sorted(writer_ms)[int(len(writer_ms) * 0.95)], 1)
    r_p50 = round(statistics.median(reader_ms), 1)
    r_p95 = round(sorted(reader_ms)[int(len(reader_ms) * 0.95)], 1)
    print(
        f"[PASS] 2. 50-thread mixed load (25W + 25R): 0 errors | wall={round(total_wall_ms, 1)}ms | "
        f"writer p50={w_p50}ms p95={w_p95}ms | reader p50={r_p50}ms p95={r_p95}ms"
    )

    # 3. Session pruning removes expired & revoked tokens while keeping active ones
    tok_active = auth_guard._create_signed_session_token("active@shrtrinity.com")
    conn = auth_guard.get_db_connection()
    conn.execute(
        "INSERT INTO akshara_sessions (token_hash, user_email, expires_at, revoked) VALUES (?, ?, ?, 0)",
        ("expired_hash_test", "exp@shrtrinity.com", int(time.time()) - 100),
    )
    conn.execute(
        "INSERT INTO akshara_sessions (token_hash, user_email, expires_at, revoked) VALUES (?, ?, ?, 1)",
        ("revoked_hash_test", "rev@shrtrinity.com", int(time.time()) + 3600),
    )
    conn.commit()
    conn.close()
    pruned = auth_guard.prune_expired_sessions()
    assert pruned == 2, f"Expected 2 pruned sessions, got {pruned}"
    assert auth_guard._verify_signed_session_token(tok_active) == "active@shrtrinity.com"
    print("[PASS] 3. prune_expired_sessions() deleted 2 expired/revoked tokens and kept active session")

    # 4. WAL-safe online SQLite backup & integrity check
    fd_b, bak_path = tempfile.mkstemp(prefix="akshara_bak_", suffix=".db")
    os.close(fd_b)
    try:
        src_conn = sqlite3.connect(_tmp_db, timeout=15.0)
        dst_conn = sqlite3.connect(bak_path, timeout=15.0)
        src_conn.backup(dst_conn)
        src_conn.close()
        chk = dst_conn.execute("PRAGMA integrity_check").fetchone()[0]
        cnt = dst_conn.execute("SELECT COUNT(*) FROM akshara_reading_assessments").fetchone()[0]
        dst_conn.close()
        assert chk == "ok" and cnt == 25, f"Backup check failed: integrity={chk}, cnt={cnt}"
        print(f"[PASS] 4. Online WAL-safe SQLite backup verified (integrity_check=ok, {cnt}/25 assessments preserved)")
    finally:
        cleanup([bak_path])

    # 5. Nginx security headers & backup shell script present
    ngx = open(os.path.join(REPO, "deploy", "nginx_aksharamitra.conf"), "r", encoding="utf-8").read()
    assert "Strict-Transport-Security" in ngx and "Permissions-Policy" in ngx
    bak_sh = open(os.path.join(REPO, "deploy", "backup_aksharamitra_db.sh"), "r", encoding="utf-8").read()
    assert ".backup" in bak_sh and "PRAGMA integrity_check" in bak_sh and "chmod 600" in bak_sh
    print("[PASS] 5. Nginx HSTS & Permissions-Policy headers and WAL-safe backup script verified")

    print("\nALL 5 STAGE 6 SECURITY, PERFORMANCE & RELIABILITY CHECKS PASSED!")


if __name__ == "__main__":
    try:
        main()
    finally:
        cleanup()
