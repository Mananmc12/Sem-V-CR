from Crypto.Cipher import AES
plaintext = input("Enter plaintext (length must be multiple of 16): ")
if len(plaintext) % 16 != 0:
    raise ValueError("Plaintext length must be multiple of 16 for AES.")
key = b"thisis16bytekey!" 
cipher = AES.new(key, AES.MODE_ECB)  
ciphertext = cipher.encrypt(plaintext.encode('utf-8'))
print("\nCiphertext (hex):", ciphertext.hex())
decipher = AES.new(key, AES.MODE_ECB)
decrypted_text = decipher.decrypt(ciphertext).decode('utf-8')
print("Decrypted Plaintext:", decrypted_text)