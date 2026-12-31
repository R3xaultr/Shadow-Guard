import socket
import threading
from datetime import datetime

HONEY_BANNER = r"""
  _   _                         _____                 

 | | | | ___  _ __   ___ _   _ |_   _| __ __ _ _ __  

 | |_| |/ _ \| '_ \ / _ \ | | |  | || '__/ _` | '_ \ 
 |  _  | (_) | | | |  __/ |_| |  | || | | (_| | |_) |
 |_| |_|\___/|_| |_|\___|\__, |  |_||_|  \__,_| .__/ 
                         |___/                |_|    

      Decoy Port & Intrusion Logger | by R3xaul
=====================================================
"""

TRAP_PORTS = {
    2222: b"SSH-2.0-OpenSSH_8.9p1 Ubuntu-3ubuntu0.6\r\n",
    2121: b"220 (vsFTPd 3.0.5)\r\n",
    8080: b"HTTP/1.1 200 OK\r\nServer: Apache/2.4.52\r\n\r\n<h1>Admin Login</h1>"
}

def start_trap(port, fake_banner):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    try:
        server.bind(("0.0.0.0", port))
        server.listen(5)
    except Exception as e:
        print(f"[Hata] Port {port} açılamadı: {e}")
        return

    while True:
        try:
            client, addr = server.accept()
            client_ip, _ = addr
            client.settimeout(3)
            client.sendall(fake_banner)
            try:
                data = client.recv(1024).decode("utf-8", errors="ignore").strip()
            except Exception:
                data = "Veri gönderilmedi"

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_line = f"[{timestamp}] Yakalandı IP: {client_ip} -> Port: {port} | Veri: {data}"
            print(log_line)

            with open("honeypot_logs.txt", "a", encoding="utf-8") as log_file:
                log_file.write(log_line + "\n")

            client.close()
        except Exception:
            pass

def run():
    print(HONEY_BANNER)
    for port, banner in TRAP_PORTS.items():
        threading.Thread(target=start_trap, args=(port, banner), daemon=True).start()
        print(f"[Aktif] Sahte servis dinleniyor. Port: {port}")

    input("\nTuzak portlar aktif! Durdurmak için Enter'a basın...\n")

if __name__ == "__main__":
    run()
