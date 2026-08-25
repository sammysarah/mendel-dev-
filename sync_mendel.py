import subprocess

def git_status_check():
    print("[*] Prüfe Git-Status für sammysarah/mendel-dev...")
    result = subprocess.run(["git", "-C", "/home/sammy/mendel-dev", "status", "-s"], capture_output=True, text=True)
    if result.stdout.strip():
        print(f"[+] Lokale Änderungen gefunden:\n{result.stdout}")
    else:
        print("[+] Repository ist sauber und synchronisiert.")

if __name__ == "__main__":
    git_status_check()
