"""Runs last: nothing in the suite may have tried the network or Gemini."""
import socket
import unittest

import tests


class NoNetworkTest(unittest.TestCase):
    def test_1_no_attempt_was_made_by_the_suite(self):
        self.assertEqual(tests.ATTEMPTS, [])

    def test_2_the_guard_works(self):
        before = list(tests.ATTEMPTS)
        try:
            with self.assertRaises(tests.Blocked):
                socket.getaddrinfo("example.com", 443)
            with self.assertRaises(tests.Blocked), socket.socket() as s:
                s.connect(("192.0.2.1", 443))
            with self.assertRaises(tests.Blocked):
                from google import genai  # noqa: F401
        finally:
            tests.ATTEMPTS[:] = before

    def test_3_the_guard_sees_pg8000(self):
        import pg8000.dbapi
        before = list(tests.ATTEMPTS)
        try:
            with self.assertRaises(Exception):
                pg8000.dbapi.connect(user="u", password="p", database="d", host="192.0.2.1", port=5432)
            self.assertEqual(len(tests.ATTEMPTS), len(before) + 1)
        finally:
            tests.ATTEMPTS[:] = before
