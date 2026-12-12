
import socket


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

    for port in range(start_port, end_port + 1):
        scan_port(host, port)


if __name__ == "__main__":
    host = "127.0.0.1"
    start_port = 7998
    end_port = 8002

    scan_range(host, start_port, end_port)
