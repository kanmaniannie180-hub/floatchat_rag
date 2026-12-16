"""Database connections. Connection strings come from environment variables;
passwords live in .env, which Git ignores (see .env.example)."""
import os
import string
from pathlib import Path
from urllib.parse import unquote, urlparse

import pg8000.dbapi

ROOT = Path(__file__).resolve().parents[1]

OWNER_URL = "FLOATCHAT_DATABASE_URL"        # schema and ingestion only
READ_ONLY_URL = "FLOATCHAT_RO_DATABASE_URL"  # all query code
# what a connection needs from .env (the URLs may refer to the passwords and the port)
DATABASE_SETTINGS = ("POSTGRES_PASSWORD", "FLOATCHAT_RO_PASSWORD", "POSTGRES_PORT", OWNER_URL, READ_ONLY_URL)


def load_env(path=ROOT / ".env", names=None):
    """Load KEY=VALUE lines into os.environ without overriding existing
    variables. ${NAME} is expanded from variables loaded before or already set.
    names, if given, limits which keys are loaded."""
    if not Path(path).exists():
        return
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        if names is not None and key.strip() not in names:
            continue
        value = string.Template(value.strip()).safe_substitute(os.environ)
        os.environ.setdefault(key.strip(), value)


def connect(variable=READ_ONLY_URL):
    """Open a connection using the URL in the named environment variable. Only the database
    settings are read from .env: a process that connects does not thereby get the model key."""
    load_env(names=DATABASE_SETTINGS)
    url = os.environ.get(variable)
    if not url:
        raise RuntimeError(f"{variable} is not set; copy .env.example to .env")
    parts = urlparse(url)
    return pg8000.dbapi.connect(
        user=unquote(parts.username),
        password=unquote(parts.password or ""),
        host=parts.hostname,
        port=parts.port or 5432,
        database=parts.path.lstrip("/"),
    )
