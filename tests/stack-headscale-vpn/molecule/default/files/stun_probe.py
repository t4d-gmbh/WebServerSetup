#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Jonas I. Liechti <j-i-l@t4d.ch>
#
# SPDX-License-Identifier: GPL-3.0-or-later
"""Send a STUN binding request and require a valid binding success response."""

import os
import socket
import struct
import sys

MAGIC_COOKIE = 0x2112A442
BINDING_REQUEST = 0x0001
BINDING_SUCCESS = 0x0101


def main() -> int:
    """Probe the STUN endpoint and return a process exit code."""
    host = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
    port = int(sys.argv[2]) if len(sys.argv) > 2 else 3478
    transaction_id = os.urandom(12)
    request = struct.pack("!HHI12s", BINDING_REQUEST, 0, MAGIC_COOKIE, transaction_id)

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.settimeout(3)
        sock.sendto(request, (host, port))
        response, _ = sock.recvfrom(2048)

    if len(response) < 20:
        print("STUN response is shorter than the 20-byte header")
        return 1

    message_type, _, magic_cookie, response_transaction_id = struct.unpack(
        "!HHI12s", response[:20]
    )
    if message_type != BINDING_SUCCESS:
        print(f"unexpected STUN message type: 0x{message_type:04x}")
        return 1
    if magic_cookie != MAGIC_COOKIE:
        print("STUN response has the wrong magic cookie")
        return 1
    if response_transaction_id != transaction_id:
        print("STUN response has the wrong transaction ID")
        return 1

    print("STUN binding success")
    return 0


if __name__ == "__main__":
    sys.exit(main())
