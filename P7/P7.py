from Crypto.Cipher import DES
plaintext = input("Enter plaintext (length must be multiple of 8): ")
if len(plaintext) % 8 != 0:
    raise ValueError("Plaintext length must be multiple of 8 for DES.")
key = b"8bytekey"  
cipher = DES.new(key, DES.MODE_ECB)   
ciphertext = cipher.encrypt(plaintext.encode('utf-8'))
print("\nCiphertext (hex):", ciphertext.hex())
decipher = DES.new(key, DES.MODE_ECB)
recovered_text = decipher.decrypt(ciphertext).decode('utf-8')
print("Recovered Plaintext:", recovered_text)
print("\n--- Testing Info ---")
print("Input Length:", len(plaintext))
print("Ciphertext Length:", len(ciphertext))