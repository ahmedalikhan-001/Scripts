import socket

# --------- ASCII Banner ---------
def print_banner():
    banner = r"""
     ___    _   _               _     _ _       
    / _ \  | | | | ___  _ __ __| |__ (_) |_ ___ 
   | | | | | |_| |/ _ \| '__/ _` '_ \| | __/ _ \
   | |_| | |  _  | (_) | | | (_| | | | | ||  __/
    \___/  |_| |_|\___/|_|  \__,_| |_|_|\__\___|
    
                Ahmed Ali - Port Scanner
    """
    print(banner)

# --------- Port Scanner ---------
def scan_ports(target, port_range=100):
    print(f"\nScanning {target} for open ports (1 to {port_range})...\n")
    open_ports = []
    for port in range(1, port_range + 1):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            result = sock.connect_ex((target, port))
            if result == 0:
                print(f"Port {port}: OPEN")
                open_ports.append(port)
            sock.close()
        except socket.error:
            print("Couldn't connect to server.")
            break
    if not open_ports:
        print("No open ports found.")
    else:
        print(f"\nTotal Open Ports: {len(open_ports)}")

# --------- Main Function ---------
if __name__ == "__main__":
    print_banner()
    target_ip = input("Enter target IP or domain: ")
    scan_ports(target_ip, port_range=100)
