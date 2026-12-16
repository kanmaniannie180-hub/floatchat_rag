"""CI only: listen on port 443, where the Gemini host name has been pointed, and write
down every connection. Usage (as root): python3 scripts/gemini_trap.py <hits file>"""
import socket
import sys
import threading


def listen(family, address, path):
    with socket.socket(family) as server:
        if family == socket.AF_INET6:
            server.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 1)
        server.bind((address, 443))
        server.listen()
        while True:
            connection, _ = server.accept()
            with open(path, "a") as hits:
                hits.write("connection\n")
            connection.close()


if __name__ == "__main__":
    threading.Thread(target=listen, args=(socket.AF_INET6, "::1", sys.argv[1]), daemon=True).start()
    listen(socket.AF_INET, "127.0.0.1", sys.argv[1])
