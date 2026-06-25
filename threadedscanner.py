import socket
from concurrent.futures import ThreadPoolExecutor

common_ports = {
    20: "FTP Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP"
}

def scan_port(ip, port):
    try: 
        sock= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((ip, port))

        
        if result == 0:
            try:
                sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
                banner = sock.recv(1024).decode(errors="ignore").strip()
            except:
                banner = "No banner"

            sock.close()
            return (port, banner)

        sock.close()
        return None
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

target_ip= input("Enter IP or domain: ")
print ("Scanning..")
try:
    target_ip = socket.gethostbyname(target_ip)
    
except socket.gaierror:
    print("Invalid domain or IP")
    exit()
open_ports = scan_ports(target_ip, 1, 1024)
#print(f"Open ports: {open_ports}")

for port, banner in open_ports:
    service = common_ports.get(port, "Unknown")
    print(f"[OPEN] Port {port} ({service})")
    print(f"  Banner: {banner}\n")
print("Scan complete. bla bla bla")
print ("Adding more things to report")