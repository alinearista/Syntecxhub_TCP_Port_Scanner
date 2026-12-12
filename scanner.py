
import argparse
import socket
from concurrent.futures import ThreadPoolExecutor


def scan_port(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1)
        result = sock.connect_ex((host, port))

        if result == 0:
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: Connection failed")


def scan_range(host, start_port, end_port):
    print(f"Scanning host: {host}")
    print(f"Port range: {start_port}-{end_port}")
    print("-" * 40)

    with ThreadPoolExecutor(max_workers=20) as executor:
        for port in range(start_port, end_port + 1):
            executor.submit(scan_port, host, port)


if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="TCP Port Scanner"
    )

    parser.add_argument(
        "host",
        help="Target IP address or hostname"
    )

    parser.add_argument(
        "-s", "--start",
        type=int,
        default=1,
        help="Starting port"
    )

    parser.add_argument(
        "-e", "--end",
        type=int,
        default=1024,
        help="Ending port"
    )

    args = parser.parse_args()

    if not 1 <= args.start <= args.end <= 65535:
        parser.error("Invalid port range.")

    scan_range(args.host, args.start, args.end)
