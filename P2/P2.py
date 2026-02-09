from cryptography.fernet import Fernet
import hashlib
import bcrypt
import os

def caesar_cipher_encrypt(text, shift):
    encrypted_text = []
    for ch in text:
        if ch.isalpha():
            shift_base = ord('a') if ch.islower() else ord('A')
            encrypted_char = chr((ord(ch) - shift_base + shift) % 26 + shift_base)
            encrypted_text.append(encrypted_char)
        else:
            encrypted_text.append(ch)
    return ''.join(encrypted_text)

def caesar_cipher_decrypt(text, shift):
    return caesar_cipher_encrypt(text, -shift)

# ===== Simulating classmates' encryption methods =====
password = input("Enter password to encrypt: ")
print(f"\nOriginal Password: {password}")

# 1. Fernet Encryption
print("\n[1] Fernet Encryption & Decryption:")
fernet_key = Fernet.generate_key()
fernet_cipher = Fernet(fernet_key)
fernet_encrypted = fernet_cipher.encrypt(password.encode())
print("Encrypted:", fernet_encrypted)
fernet_decrypted = fernet_cipher.decrypt(fernet_encrypted).decode()
print("Decrypted:", fernet_decrypted)

# 2. MD5 Hash
print("\n[2] MD5 Hashing:")
md5_hash = hashlib.md5(password.encode()).hexdigest()
print("MD5 Hash:", md5_hash)

# 3. SHA256 Hash
print("\n[3] SHA256 Hashing:")
sha256_hash = hashlib.sha256(password.encode()).hexdigest()
print("SHA256 Hash:", sha256_hash)

# 4. SHA512 Hash
print("\n[4] SHA512 Hashing:")
sha512_hash = hashlib.sha512(password.encode()).hexdigest()
print("SHA512 Hash:", sha512_hash)

# 5. PBKDF2
print("\n[5] PBKDF2 Hashing:")
pbkdf2_salt = os.urandom(16)
pbkdf2_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), pbkdf2_salt, 100000)
print("Salt:", pbkdf2_salt.hex())
print("Hash:", pbkdf2_hash.hex())

# 6. bcrypt
print("\n[6] bcrypt Hashing:")
bcrypt_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
print("bcrypt Hash:", bcrypt_hash.decode())

# 7. scrypt
print("\n[7] scrypt Hashing:")
scrypt_salt = os.urandom(16)
scrypt_hash = hashlib.scrypt(password.encode(), salt=scrypt_salt, n=16384, r=8, p=1)
print("Salt:", scrypt_salt.hex())
print("Hash:", scrypt_hash.hex())

# 8. Caesar Cipher
print("\n[8] Caesar Cipher Encryption & Decryption:")
shift = 3
caesar_encrypted = caesar_cipher_encrypt(password, shift)
print("Encrypted:", caesar_encrypted)
caesar_decrypted = caesar_cipher_decrypt(caesar_encrypted, shift)
print("Decrypted:", caesar_decrypted)
