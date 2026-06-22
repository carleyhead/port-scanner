print("Port scanner starting...")
import socket
def scan_port(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect_ex((ip, port))
            return result == 0
    except socket.error:
        return False

target_ip = "127.0.0.1"  # replace with target IP
ports_to_scan = [80, 443, 22, 21]  # Common ports

for port in ports_to_scan:
    if scan_port(target_ip, port):
        print(f"Port {port} is open")
    else:
        print(f"Port {port} is closed")

# scanning ports 1-100

import socket

host = "127.0.0.1"  # localhost

print(f"Scanning {host}...")

for port in range(1, 101):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(1)

    result = sock.connect_ex((host, port))

    if result == 0:
        print(f"[OPEN] Port {port}")

    sock.close()

print("Scan complete.")

git init
git add .
git commit -m "Initial port scanner"
