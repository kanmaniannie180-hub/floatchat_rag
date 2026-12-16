# Database (Phase 1)

PostgreSQL in Docker, bound to `127.0.0.1:5433` only. No API key and no Gemini call.

    copy .env.example .env          # then set both passwords (letters and digits)
    .venv\Scripts\python -m pip install -r db/requirements.txt
    docker compose up -d --wait
    .venv\Scripts\python -m db.ingest                 # loads views/data/raw/, safe to rerun
    .venv\Scripts\python -m unittest discover -s tests -t .

The role `floatchat_ro` is created when the data volume is first made. If the
volume already exists, run `docker compose down -v` first (this deletes the data).

- `FLOATCHAT_DATABASE_URL`: owner, used by `db.ingest` only.
- `FLOATCHAT_RO_DATABASE_URL`: read-only, used by `db.queries` and all query code.

## Definitions

- **Level:** an N_LEVELS slot with any value or any non-blank QC flag. Padding is not stored.
- **`is_short`:** fewer than 10 levels. **`has_no_good_pressure`:** no level whose
  pressure (raw for mode R, adjusted for A and D) has QC 1 or 2.
- Views `v_profiles`, `v_levels`, `v_surface` apply the QC and 10 dbar rules.
  Query the views, not the tables.
- `ingest_runs` has one row per file per run: SHA-256, status, counts, rejected rows.
