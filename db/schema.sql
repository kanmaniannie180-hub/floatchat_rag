-- Phase 1 schema. Safe to re-run.
-- Tables hold what the files say. The views apply the QC rules:
--   * data mode R uses raw values; A and D use adjusted values
--   * only QC flags 1 and 2 are kept; pressure and each variable are checked separately
--   * a surface value is the shallowest good level at 10 dbar or shallower

CREATE TABLE IF NOT EXISTS profiles (
    profile_id            bigserial PRIMARY KEY,
    float_id              text        NOT NULL,
    source_file           text        NOT NULL,
    profile_idx           integer     NOT NULL,          -- position in the file
    cycle                 integer     NOT NULL,
    data_mode             char(1)     NOT NULL CHECK (data_mode IN ('R', 'A', 'D')),
    juld                  timestamp,
    juld_qc               char(1),
    latitude              double precision,
    longitude             double precision,
    position_qc           char(1),
    n_levels              integer     NOT NULL,
    is_short              boolean     NOT NULL,          -- fewer than 10 levels
    has_no_good_pressure  boolean     NOT NULL,
    UNIQUE (source_file, profile_idx),
    UNIQUE (float_id, cycle)
);

CREATE TABLE IF NOT EXISTS levels (
    profile_id   bigint   NOT NULL REFERENCES profiles ON DELETE CASCADE,
    level_idx    integer  NOT NULL,
    pres_raw     double precision,  pres_raw_qc  char(1),
    pres_adj     double precision,  pres_adj_qc  char(1),
    temp_raw     double precision,  temp_raw_qc  char(1),
    temp_adj     double precision,  temp_adj_qc  char(1),
    psal_raw     double precision,  psal_raw_qc  char(1),
    psal_adj     double precision,  psal_adj_qc  char(1),
    PRIMARY KEY (profile_id, level_idx)
);

CREATE TABLE IF NOT EXISTS ingest_runs (
    run_id           uuid        NOT NULL,
    source_file      text        NOT NULL,
    sha256           text        NOT NULL,
    status           text        NOT NULL CHECK (status IN ('loaded', 'unchanged', 'failed')),
    profiles_loaded  integer     NOT NULL,
    levels_loaded    integer     NOT NULL,
    rows_rejected    integer     NOT NULL,
    rejected         jsonb       NOT NULL DEFAULT '[]',
    started_at       timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY (run_id, source_file)
);

-- One row per profile; position and date are NULL unless their QC is 1 or 2.
CREATE OR REPLACE VIEW v_profiles AS
SELECT profile_id, float_id, cycle, data_mode, n_levels, is_short, has_no_good_pressure,
       CASE WHEN juld_qc     IN ('1', '2') THEN juld      END AS date,
       CASE WHEN position_qc IN ('1', '2') THEN latitude  END AS lat,
       CASE WHEN position_qc IN ('1', '2') THEN longitude END AS lon
FROM profiles;

-- One row per level with good pressure. Temperature and salinity are NULL
-- where their own QC is not 1 or 2.
CREATE OR REPLACE VIEW v_levels AS
SELECT l.profile_id, p.float_id, p.cycle, l.level_idx, s.pressure,
       CASE WHEN s.t_qc IN ('1', '2') THEN s.temperature END AS temperature,
       CASE WHEN s.s_qc IN ('1', '2') THEN s.salinity    END AS salinity
FROM levels l
JOIN profiles p USING (profile_id)
CROSS JOIN LATERAL (
    SELECT CASE WHEN p.data_mode = 'R' THEN l.pres_raw    ELSE l.pres_adj    END AS pressure,
           CASE WHEN p.data_mode = 'R' THEN l.pres_raw_qc ELSE l.pres_adj_qc END AS p_qc,
           CASE WHEN p.data_mode = 'R' THEN l.temp_raw    ELSE l.temp_adj    END AS temperature,
           CASE WHEN p.data_mode = 'R' THEN l.temp_raw_qc ELSE l.temp_adj_qc END AS t_qc,
           CASE WHEN p.data_mode = 'R' THEN l.psal_raw    ELSE l.psal_adj    END AS salinity,
           CASE WHEN p.data_mode = 'R' THEN l.psal_raw_qc ELSE l.psal_adj_qc END AS s_qc
) s
WHERE s.p_qc IN ('1', '2') AND s.pressure IS NOT NULL;

-- One row per profile. A surface value exists only if a good level at
-- 10 dbar or shallower has a good value for that variable.
CREATE OR REPLACE VIEW v_surface AS
SELECT p.profile_id, p.float_id, p.cycle,
       (SELECT t.temperature FROM v_levels t
         WHERE t.profile_id = p.profile_id AND t.pressure <= 10 AND t.temperature IS NOT NULL
         ORDER BY t.pressure, t.level_idx LIMIT 1) AS surface_temperature,
       (SELECT t.salinity FROM v_levels t
         WHERE t.profile_id = p.profile_id AND t.pressure <= 10 AND t.salinity IS NOT NULL
         ORDER BY t.pressure, t.level_idx LIMIT 1) AS surface_salinity
FROM profiles p;

CREATE INDEX IF NOT EXISTS levels_profile_idx ON levels (profile_id);

DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'floatchat_ro') THEN
        GRANT SELECT ON ALL TABLES IN SCHEMA public TO floatchat_ro;
    END IF;
END
$$;
