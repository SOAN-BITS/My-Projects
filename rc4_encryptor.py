import sys
import os

KEY = b"Malav3l0ck"

def rc4_init(key: bytes) -> list[int]:
    S = list(range(256))
    j = 0
    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]
    return S

def rc4_stream(S: list[int], data: bytes) -> bytes:
    i = j = 0
    out = bytearray()
    S = S[:]
    for byte in data:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        out.append(byte ^ S[(S[i] + S[j]) % 256])
    return bytes(out)

def encrypt_file(path: str) -> None:
    if not os.path.exists(path):
        raise FileNotFoundError(f"Target not found: {path}")

    with open(path, "rb") as f:
        plaintext = f.read()

    S = rc4_init(KEY)
    ciphertext = rc4_stream(S, plaintext)

    with open(path, "wb") as f:
        f.write(ciphertext)

    print(f"[+] Encrypted {len(ciphertext)} bytes -> {path}")
    print(f"[+] Key: {KEY.decode()}")
    print(f"[+] First 16 bytes (hex): {ciphertext[:16].hex()}")

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "file.txt"
    encrypt_file(target)
