import hashlib
import shutil
import subprocess
import sys
import os

TARGET = "files.txt"
BACKUP = "files.txt.orig"

def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def run(script: str) -> None:
    result = subprocess.run(
        [sys.executable, script, TARGET],
        capture_output=True, text=True
    )
    print(result.stdout.strip())
    if result.returncode != 0:
        raise RuntimeError(f"{script} failed: {result.stderr.strip()}")

if not os.path.exists(TARGET):
    with open(TARGET, "wb") as f:
        f.write(b"This is the original file content.\nRC4 encryption test.\nLine three.\n")
    print(f"[*] Created test {TARGET}")

shutil.copy2(TARGET, BACKUP)
original_hash = sha256(TARGET)
print(f"[*] Original SHA256:  {original_hash}")

run("rc4_encryptor.py")
encrypted_hash = sha256(TARGET)
print(f"[*] Encrypted SHA256: {encrypted_hash}")

if original_hash == encrypted_hash:
    raise AssertionError("Encryption produced no change — cipher failed")
print("[+] Encryption verified: file content changed")

run("rc4_decryptor.py")
restored_hash = sha256(TARGET)
print(f"[*] Restored SHA256:  {restored_hash}")

if original_hash != restored_hash:
    raise AssertionError(f"Restore failed — hash mismatch\n  expected: {original_hash}\n  got:      {restored_hash}")

print("[+] Verification PASSED — decrypted file matches original")
os.remove(BACKUP)
