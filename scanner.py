
import argparse
import socket
import errno
import logging
import math
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed


# Configure logging
logging.basicConfig(
    filename="scan_results.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)


# Scan an individual TCP port
def scan_port(host, port, timeout):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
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

    message = f"Host {host} | Port {port}: {status}"
    print(message)
    logging.info(message)

    return port, status


# Scan a range of ports concurrently
def scan_range(host, start_port, end_port, threads, timeout):

    start_time = time.perf_counter()
    results = []

    print(f"Scanning host: {host}")
    print(f"Port range: {start_port}-{end_port}")
    print(f"Worker threads: {threads}")
    print(f"Connection timeout: {timeout} seconds")
    print("-" * 40)

    logging.info(
        f"Scan started | Host: {host} | "
        f"Ports: {start_port}-{end_port} | "
        f"Threads: {threads} | Timeout: {timeout}s"
    )

    with ThreadPoolExecutor(max_workers=threads) as executor:

        futures = {
            executor.submit(scan_port, host, port, timeout): port
            for port in range(start_port, end_port + 1)
        }

        for future in as_completed(futures):
            try:
                results.append(future.result())

            except Exception as error:
                port = futures[future]
                status = f"ERROR - {error}"
                results.append((port, status))
                logging.error(f"Host {host} | Port {port}: {status}")
                print(f"Host {host} | Port {port}: {status}")

    elapsed_time = time.perf_counter() - start_time

    # Generate scan statistics
    counts = Counter(
        "ERROR" if status.startswith("ERROR") else status
        for port, status in results
    )

    open_ports = sorted(
        port for port, status in results
        if status == "OPEN"
    )

    total_ports = len(results)
    open_percentage = (
        counts["OPEN"] / total_ports * 100
        if total_ports else 0
    )

    # Generate scan summary
    summary = (
        f"\nSCAN SUMMARY\n"
        f"{'=' * 40}\n"
        f"Target host: {host}\n"
        f"Total ports scanned: {total_ports}\n"
        f"Open ports: {counts['OPEN']}\n"
        f"Closed ports: {counts['CLOSED']}\n"
        f"Timeouts: {counts['TIMEOUT']}\n"
        f"Unreachable: {counts['UNREACHABLE']}\n"
        f"Errors: {counts['ERROR']}\n"
        f"Open port percentage: {open_percentage:.2f}%\n"
        f"Open port list: {open_ports}\n"
        f"Execution time: {elapsed_time:.3f} seconds\n"
        f"{'=' * 40}"
    )

    print(summary)

    logging.info(
        f"Scan summary | Host: {host} | "
        f"Total: {total_ports} | "
        f"Open: {counts['OPEN']} | "
        f"Closed: {counts['CLOSED']} | "
        f"Timeouts: {counts['TIMEOUT']} | "
        f"Unreachable: {counts['UNREACHABLE']} | "
        f"Errors: {counts['ERROR']} | "
        f"Open percentage: {open_percentage:.2f}% | "
        f"Open ports: {open_ports} | "
        f"Duration: {elapsed_time:.3f}s"
    )

    logging.info(f"Scan completed | Host: {host}")

    print("Scan completed. Results saved to scan_results.log")

    return results


# Command-line interface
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

    parser.add_argument(
        "-t", "--threads",
        type=int,
        default=20,
        help="Number of concurrent worker threads"
    )

    parser.add_argument(
        "--timeout",
        type=float,
        default=2.0,
        help="Connection timeout in seconds"
    )

    args = parser.parse_args()

    # Validate port range
    if not 1 <= args.start <= args.end <= 65535:
        parser.error("Invalid port range.")

    # Validate worker threads
    if not 1 <= args.threads <= 100:
        parser.error("Threads must be between 1 and 100.")

    # Validate connection timeout
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("Timeout must be a positive finite number.")

    # Start the scanner
    scan_range(
        args.host,
        args.start,
        args.end,
        args.threads,
        args.timeout
    )
