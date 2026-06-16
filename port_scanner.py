import socket
from datetime import datetime

GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

print("=" * 60)
print(f"{YELLOW}      TACTICAL NETWORK PORT SCANNER v1.0{RESET}")
print("=" * 60)

target_host = input("Enter target IP or website (e.g., 127.0.0.1): ")

# Resolve hostname to IP
try:
    target_ip = socket.gethostbyname(target_host)
except socket.gaierror:
    print(f"{RED}[-] Invalid hostname or IP address.{RESET}")
    exit()

print(f"\n{CYAN}[*] Target:{RESET} {target_host}")
print(f"{CYAN}[*] Resolved IP:{RESET} {target_ip}")
print(f"{CYAN}[*] Scan Started:{RESET} {datetime.now()}")
print("-" * 60)

# Common ports and their services
ports = {
    21: "FTP",
    22: "SSH",
    80: "HTTP",
    443: "HTTPS",
    3389: "RDP"
}

open_ports = 0

for port, service in ports.items():

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target_ip, port))

    if result == 0:
        open_ports += 1
        print(f"[{GREEN}OPEN{RESET}]   Port {port} ({service}) is accessible.")
    else:
        print(f"[{RED}CLOSED{RESET}] Port {port} ({service}) is closed.")

    s.close()

print("-" * 60)
print(f"{CYAN}[*] Open Ports Found:{RESET} {open_ports}")
print(f"{CYAN}[*] Scan Finished:{RESET} {datetime.now()}")
print(f"{YELLOW}[*] Port Exposure Assessment Complete!{RESET}")
print("=" * 60)