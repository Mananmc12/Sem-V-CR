import string

def encrypt(text, shift):
    result = []
    for char in text:
        if char.isupper():
            idx = (ord(char) - ord('A') + shift) % 26
            result.append(chr(ord('A') + idx))
        elif char.islower():
            idx = (ord(char) - ord('a') + shift) % 26
            result.append(chr(ord('a') + idx))
        else:
            result.append(char)
    return ''.join(result)

def decrypt(ciphertext, shift):
    return encrypt(ciphertext, -shift)

def brute_force(ciphertext, original_text):
    print("\nBrute-force analysis (Shift Cipher):")
    for shift in range(1, 26):
        attempt = decrypt(ciphertext, shift)
        print(f"Shift {shift:2}: {attempt}")
        if attempt == original_text:
            print(f"\nCorrect decryption found at shift {shift}!")
            break

def main():
    print("--- Caesar & Shift Cipher Demo ---")
    text = input("Enter plain text: ")
    while True:
        try:
            user_shift = int(input("Enter shift value (0-25) for custom shift cipher: "))
            if 0 <= user_shift <= 25:
                break
            else:
                print("Shift must be between 0 and 25.")
        except ValueError:
            print("Please enter a valid integer.")

    # Classic Caesar Cipher (shift=3)
    caesar_encrypted = encrypt(text, 3)
    caesar_decrypted = decrypt(caesar_encrypted, 3)
    print(f"\nClassic Caesar Cipher (shift=3):")
    print(f"Encrypted: {caesar_encrypted}")
    print(f"Decrypted: {caesar_decrypted}")

    # Custom Shift Cipher
    custom_encrypted = encrypt(text, user_shift)
    custom_decrypted = decrypt(custom_encrypted, user_shift)
    print(f"\nCustom Shift Cipher (shift={user_shift}):")
    print(f"Encrypted: {custom_encrypted}")
    print(f"Decrypted: {custom_decrypted}")

    # Brute-force analysis
    brute_force(custom_encrypted, text)

if __name__ == "__main__":
    main()
