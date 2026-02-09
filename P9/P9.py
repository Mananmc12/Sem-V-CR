import sys
import math

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(math.isqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def modinv(a, m):
    # Extended Euclidean Algorithm
    m0, x0, x1 = m, 0, 1
    while a > 1:
        q = a // m
        a, m = m, a % m
        x0, x1 = x1 - q * x0, x0
    return x1 % m0

def get_prime(prompt):
    while True:
        try:
            num = int(input(prompt))
            if is_prime(num):
                return num
            else:
                print("Number is not prime. Try again.")
        except ValueError:
            print("Invalid input. Enter an integer.")

def get_e(phi):
    for e in range(2, phi):
        if gcd(e, phi) == 1:
            return e
    raise Exception("No valid 'e' found.")

def rsa_keygen(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)
    e = get_e(phi)
    d = modinv(e, phi)
    return (e, n), (d, n)

def encrypt(plaintext, pubkey):
    e, n = pubkey
    cipher = [pow(ord(char), e, n) for char in plaintext]
    return cipher

def decrypt(ciphertext, privkey):
    d, n = privkey
    chars = [chr(pow(c, d, n)) for c in ciphertext]
    return ''.join(chars)

def main():
    print("RSA Encryption/Decryption Demo")
    p = get_prime("Enter prime number p: ")
    q = get_prime("Enter prime number q: ")
    plaintext = input("Enter plaintext message: ")

    pubkey, privkey = rsa_keygen(p, q)
    print(f"Public Key: {pubkey}")
    print(f"Private Key: {privkey}")

    ciphertext = encrypt(plaintext, pubkey)
    print("Ciphertext:", ciphertext)

    decrypted = decrypt(ciphertext, privkey)
    print("Decrypted text:", decrypted)
    print("\nTesting decryption with wrong key:")
    wrong_privkey = (privkey[0] + 1, privkey[1])
    try:
        wrong_decrypted = decrypt(ciphertext, wrong_privkey)
        print("Decrypted with wrong key:", wrong_decrypted)
    except Exception as ex:
        print("Decryption failed:", ex)

if __name__ == "__main__":
    main()