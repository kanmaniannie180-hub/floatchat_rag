"""Guard for the whole suite: no network and no Gemini. Every attempt is refused AND
recorded, so an attempt that the code under test swallows still fails
tests/test_zz_no_network.py, which runs last. Loopback is allowed (local database).
Database connections through pg8000 (pure Python) are seen. Sockets opened by native
code or by subprocesses are not."""
import importlib.abc
import socket
import sys

ATTEMPTS = []
LOOPBACK = {"127.0.0.1", "::1", "localhost"}


class Blocked(RuntimeError):
    pass


def _refuse(what):
    ATTEMPTS.append(what)
    raise Blocked(f"tests may not use {what}")


def _check(address):
    host = address[0] if isinstance(address, tuple) else None
    if host is not None and host not in LOOPBACK:
        _refuse(f"the network ({host})")


_connect, _connect_ex, _getaddrinfo = socket.socket.connect, socket.socket.connect_ex, socket.getaddrinfo


def _guarded_connect(self, address):
    _check(address)
    return _connect(self, address)


def _guarded_connect_ex(self, address):
    _check(address)
    return _connect_ex(self, address)


def _guarded_getaddrinfo(host, *args, **kwargs):
    if host is not None:
        _check((host, 0))
    return _getaddrinfo(host, *args, **kwargs)


class _NoGemini(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name == "google.genai" or name.startswith(("google.genai.", "google.generativeai")):
            _refuse(f"Gemini (import of {name})")
        return None


socket.socket.connect = _guarded_connect
socket.socket.connect_ex = _guarded_connect_ex
socket.getaddrinfo = _guarded_getaddrinfo
sys.meta_path.insert(0, _NoGemini())
