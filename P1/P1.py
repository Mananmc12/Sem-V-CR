def encrypt(password, shift):
    encrypted = ""
    for char in password:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            encrypted += chr((ord(char) - offset + shift) % 26 + offset)
        elif char.isdigit():
            encrypted += chr((ord(char) - 48 + shift) % 10 + 48)
        else:
            encrypted += char
    return encrypted

def decrypt(ciphertext, shift):
    decrypted = ""
    for char in ciphertext:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            decrypted += chr((ord(char) - offset - shift) % 26 + offset)
        elif char.isdigit():
            decrypted += chr((ord(char) - 48 - shift) % 10 + 48)
        else:
            decrypted += char
    return decrypted

password = input("Enter your password: ")
shift_value = 3

encrypted_password = encrypt(password, shift_value)
print("Encrypted password (Ciphertext):", encrypted_password)

decrypted_password = decrypt(encrypted_password, shift_value)
print("Decrypted password (Original):", decrypted_password)
