"""Connecting to the database must not pull the model key from .env into the process."""
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from db import connection

ENV = """GEMINI_API_KEY=fake-not-a-key
FLOATCHAT_API_TOKEN=fake-test-token-not-real
POSTGRES_PASSWORD=pw
POSTGRES_PORT=5999
FLOATCHAT_RO_DATABASE_URL=postgresql://ro:${POSTGRES_PASSWORD}@127.0.0.1:${POSTGRES_PORT}/x
"""


class EnvLoadingTest(unittest.TestCase):
    def test_connect_reads_only_the_database_settings(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.dict(os.environ, {}, clear=True):
            path = Path(tmp) / ".env"
            path.write_text(ENV, encoding="utf8")
            real = connection.load_env
            with mock.patch.object(connection, "load_env", lambda names=None: real(path, names)), \
                 mock.patch.object(connection.pg8000.dbapi, "connect") as dbapi:
                connection.connect()
            self.assertEqual(dbapi.call_args.kwargs["port"], 5999)
            self.assertNotIn("GEMINI_API_KEY", os.environ)
            self.assertNotIn("FLOATCHAT_API_TOKEN", os.environ)

            connection.load_env(path)                   # asked for in full, as live mode does
            self.assertIn("GEMINI_API_KEY", os.environ)
