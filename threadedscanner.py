import socket
from concurrent.futures import ThreadPoolExecutor

common_ports = {
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    21: "FTP",
    25: "SMTP",
    53: "DNS"
}

def scan_port(ip, port):
    try: 
        sock= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((ip, port))
        sock.close()
        return port if result == 0 else False
    except:
        return False
    
def scan_ports(ip, start_port, end_port):    
    open_ports =[]
    with ThreadPoolExecutor(max_workers=100) as executor:
        futures = [executor.submit(scan_port, ip, port) for port in range(start_port, end_port + 1)]
        for future in futures:
            result = future.result()
            if result:
                open_ports.append(result)
    return open_ports

target_ip= "45.33.32.156"
open_ports = scan_ports(target_ip, 1, 1024)
#print(f"Open ports: {open_ports}")

for port in open_ports:
    service = common_ports.get(port, "Unknown")
    print(f"[OPEN] Port {port} ({service})")

