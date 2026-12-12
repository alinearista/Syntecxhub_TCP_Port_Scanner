
import argparse
import socket
import errno
from concurrent.futures import ThreadPoolExecutor



def scan_port(host, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(2)
            sock.connect((host, port))
            status = "OPEN"

    except ConnectionRefusedError:
        status = "CLOSED"

    except socket.timeout:
        status = "TIMEOUT"

    except socket.gaierror:
        status = "ERROR - Invalid or unresolved hostname"

    except OSError as error:
        if error.errno in (
            errno.EHOSTUNREACH,
            errno.ENETUNREACH,
            10065,
            10051
        ):
            status = "UNREACHABLE"
        else:
            status = f"ERROR - {error}"

    print(f"Port {port}: {status}")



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
