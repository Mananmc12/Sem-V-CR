enroll_number = input("Enter Enrollment Number: ")
full_name = input("Enter Full Name: ")
shift_value = int(enroll_number[-1])
print(f"Shift Value (from enrollment number): {shift_value}")
def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        elif char.isdigit():
            result += chr((ord(char) - ord('0') + shift) % 10 + ord('0'))
        else:
            result += char
    return result
def decrypt(text, shift):
    return encrypt(text, -shift)
cipher_enroll = encrypt(enroll_number, shift_value)
print(f"Encrypted Enrollment Number: {cipher_enroll}")
cipher_name = encrypt(full_name, shift_value)
print(f"Encrypted Full Name: {cipher_name}")
decrypted_enroll = decrypt(cipher_enroll, shift_value)
decrypted_name = decrypt(cipher_name, shift_value)
print(f"Decrypted Enrollment Number: {decrypted_enroll}")
print(f"Decrypted Full Name: {decrypted_name}")
print("\nBrute-Force Attempts:")
for s in range(1, 26):
    attempt = decrypt(cipher_name, s)
    print(f"Shift={s} -> {attempt}")
    if attempt == full_name:
        print(f"Match found with shift {s}: {attempt}")
        break


    