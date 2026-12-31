import os
import re

LEAK_BANNER = r"""
  _     _____    _    _  __  _   _ _   _ _   _ _____ _____ ____  

 | |   | ____|  / \  | |/ / | | | | | | | \ | |_   _| ____|  _ \ 
 | |   |  _|   / _ \ | ' /  | |_| | | | |  \| | | | |  _| | |_) |
 | |___| |___ / ___ \| . \  |  _  | |_| | |\  | | | | |___|  _ < 
 |_____|_____/_/   \_\_|\_\ |_| |_|\___/|_| \_| |_| |_____|_| \_\

         Source Code & API Key Leak Scanner | by R3xaul
==================================================================
"""

SECRET_PATTERNS = {
    "Google API Key": r"AIza[0-9A-Za-z\-_]{35}",
    "GitHub Token": r"gh[pousr]_[A-Za-z0-9_]{36}",
    "AWS Access Key": r"AKIA[0-9A-Z]{16}",
    "Generic Secret/Pass": r"(?i)(password|passwd|secret|api_key|token)\s*=\s*['\"][^'\"]{6,}['\"]",
    "Private Key": r"-----BEGIN (RSA|OPENSSH|EC) PRIVATE KEY-----"
}

IGNORE_DIRS = ("venv", ".git", "__pycache__", "node_modules")

def scan_directory(target_dir):
    if not os.path.isdir(target_dir):
        print("[Hata] Belirtilen klasör bulunamadı.")
        return

    found_count = 0
    for root, dirs, files in os.walk(target_dir):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        for file in files:
            filepath = os.path.join(root, file)
            with open(filepath, "r", errors="ignore") as f:
                for line_num, line in enumerate(f, 1):
                    for leak_type, pattern in SECRET_PATTERNS.items():
                        if re.search(pattern, line):
                            print(f"[Sızıntı!] Tür: {leak_type} | Dosya: {filepath} (Satır {line_num})")
                            found_count += 1

    if found_count == 0:
        print("[Temiz] Klasördeki dosyalarda unutulmuş API anahtarı veya şifre bulunamadı.")
    else:
        print(f"\n[Uyarı] Toplam {found_count} adet gizli anahtar/şifre sızıntısı yakalandı!")

def run():
    print(LEAK_BANNER)
    target_dir = input("Taranacak proje klasörünün yolunu girin (mevcut klasör için '.' yazın): ").strip().strip("'\"")
    if not target_dir:
        target_dir = "."
    scan_directory(target_dir)

if __name__ == "__main__":
    run()
