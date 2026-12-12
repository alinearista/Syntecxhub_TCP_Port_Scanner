import socket
def scan_port(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(1)
        result = sock.connect_ex((host, port))

        if result == 0:
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: Connection failed")
if __name__ == "__main__":
    host = "127.0.0.1"
    port = 8000

    scan_port(host, port)