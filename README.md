# RC4 Encryption/Decryption Tools

A Python implementation of RC4 (Rivest Cipher 4) stream cipher for file encryption and decryption with automated verification.

## Overview

This project provides tools to encrypt and decrypt files using the RC4 stream cipher algorithm. It includes an encryptor, decryptor, and a verification script to test the encryption-decryption cycle.

## Files

### `rc4_encryptor.py`
Encrypts a file using RC4 cipher.

**Usage:**
```bash
python rc4_encryptor.py <file_path>
```

**Features:**
- Takes a plaintext file and encrypts it in-place
- Uses the hardcoded key: `MalwareLabKey123`
- Displays encrypted file size and a preview of the ciphertext in hex format
- Replaces original file with encrypted version

**Example:**
```bash
python rc4_encryptor.py data.txt
```

### `rc4_decryptor.py`
Decrypts a file previously encrypted with RC4 cipher.

**Usage:**
```bash
python rc4_decryptor.py <file_path>
```

**Features:**
- Takes an encrypted file and decrypts it in-place
- Uses the same hardcoded key: `MalwareLabKey123`
- Displays decrypted file size and a preview of the plaintext
- Restores original file content

**Example:**
```bash
python rc4_decryptor.py data.txt
```

### `verify.py`
Automated test and verification script that validates the encryption-decryption cycle.

**Usage:**
```bash
python verify.py
```

**What it does:**
1. Creates a test file (`file.txt`) with sample content if it doesn't exist
2. Calculates SHA256 hash of the original file
3. Encrypts the file using `rc4_encryptor.py`
4. Verifies that encryption changed the file content
5. Decrypts the file using `rc4_decryptor.py`
6. Verifies that decrypted file matches the original (by SHA256 hash)
7. Cleans up backup file if verification passes

## How RC4 Works

RC4 is a stream cipher that:
1. **Key Scheduling Algorithm (KSA)**: Initializes a 256-byte permutation table using the encryption key
2. **Pseudo-Random Generation Algorithm (PRGA)**: Generates a keystream from the permutation table
3. **XOR Operation**: Combines plaintext with keystream using XOR operation to produce ciphertext

**Note:** The same operation performs both encryption and decryption (symmetric cipher).

## Security Notice ⚠️

⚠️ **WARNING**: RC4 is cryptographically broken and should NOT be used for production security. Modern alternatives include:
- AES (Advanced Encryption Standard)
- ChaCha20
- XChaCha20

This project is for **educational purposes only** or legacy system compatibility.

## Requirements

- Python 3.6+
- No external dependencies (uses only Python standard library)

## Key Details

- **Encryption Key**: `MalwareLabKey123` (hardcoded in both encryptor and decryptor)
- **Algorithm**: RC4 stream cipher
- **File Handling**: Operates on binary file data

## Error Handling

Both encryptor and decryptor will raise `FileNotFoundError` if the target file doesn't exist.

## Example Workflow

```bash
# Create a test file
echo "Secret message" > message.txt

# Encrypt it
python rc4_encryptor.py message.txt
# Output: [+] Encrypted X bytes -> message.txt

# File is now encrypted
cat message.txt  # Shows binary/gibberish

# Decrypt it
python rc4_decryptor.py message.txt
# Output: [+] Decrypted X bytes -> message.txt

# File is restored
cat message.txt  # Shows: Secret message

# Or run verification
python verify.py
```

## Author Notes

This implementation is suitable for:
- Educational learning of stream ciphers
- Legacy system compatibility
- Malware analysis and research (in controlled environments)

For production use, employ industry-standard encryption libraries and modern algorithms.