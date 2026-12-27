"""`Relay`: passes connections on to a server that runs already, so that the address of the service
leads to it from every machine that reaches the service."""

from __future__ import annotations

import contextlib
import socket
import threading
from socketserver import BaseRequestHandler, ThreadingTCPServer

CONNECT_S = 10.0


class Relay(ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True

    def __init__(self, listen: tuple[str, int], target: tuple[str, int]) -> None:
        super().__init__(listen, _Connection)
        self.target = target


class _Connection(BaseRequestHandler):
    server: Relay

    def handle(self) -> None:
        try:
            there = socket.create_connection(self.server.target, timeout=CONNECT_S)
        except OSError:
            return  # the caller sees a connection that ends without an answer
        with there:
            there.settimeout(None)  # a model may think for a long time
            back = threading.Thread(target=_copy, args=(there, self.request), daemon=True)
            back.start()
            _copy(self.request, there)
            back.join()


def _copy(source: socket.socket, sink: socket.socket) -> None:
    with contextlib.suppress(OSError):
        while data := source.recv(65536):
            sink.sendall(data)
    with contextlib.suppress(OSError):
        sink.shutdown(socket.SHUT_WR)
