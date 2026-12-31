import os

GHOST_BANNER = r"""
   ____ _               _  _____                    
  / ___| |__   ___  ___| ||_   _| __ __ _  ___ ___  

 | |  _| '_ \ / _ \/ __| __|| || '__/ _` |/ __/ _ \ 
 | |_| | | | | (_) \__ \ |_ | || | | (_| | (_|  __/ 
  \____|_| |_|\___/|___/\__||_||_|  \__,_|\___\___| 
      Terminal & History Privacy Shredder | by R3xaul
=======================================================
"""

SENSITIVE_PATTERNS = ("password", "passwd", "token", "secret", "api_key", "apikey", "bearer", "sshpass", "mysql -p")
HISTORY_FILES = (".bash_history", ".zsh_history", ".python_history")

def scan_history():
    home = os.path.expanduser("~")
    found_count = 0

    for filename in HISTORY_FILES:
        filepath = os.path.join(home, filename)
        if os.path.isfile(filepath):
            with open(filepath, "r", errors="ignore") as s:
                for line_num, line in enumerate(s, 1):
                    if any(word in line.lower() for word in SENSITIVE_PATTERNS):
                        print(f"[Sızıntı!] {filename} (Satır {line_num}): {line.strip()}")
                        found_count += 1

    if found_count == 0:
        print("[Temiz] Terminal geçmişinde açık şifre veya token izi bulunamadı.")
    else:
        print(f"\n[Uyarı] Toplam {found_count} adet hassas komut izi tespit edildi!")

def shred_history():
    home = os.path.expanduser("~")
    for filename in HISTORY_FILES:
        filepath = os.path.join(home, filename)
        if os.path.isfile(filepath):
            size = os.path.getsize(filepath)
            if size > 0:
                with open(filepath, "wb") as f:
                    f.write(os.urandom(size))
                with open(filepath, "w") as f:
                    f.write("")
            print(f"[Silindi] {filename} üzerine rastgele veri yazıldı ve sıfırlandı.")

def run():
    print(GHOST_BANNER)
    scan_history()
    choice = input("\nTüm terminal geçmişini geri getirilemez şekilde temizlemek ister misin? (e/h): ").strip().lower()
    if choice == "e":
        shred_history()
    else:
        print("[İptal] Geçmiş dosyalarına dokunulmadı.")

if __name__ == "__main__":
    run()
