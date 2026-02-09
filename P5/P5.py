def encrypt_rail_fence(plaintext, rails):
    if rails == 1:
        return plaintext

    # Create the rail matrix
    rail = [['\n' for _ in range(len(plaintext))]
                  for _ in range(rails)]
    dir_down = False
    row, col = 0, 0

    # Place the characters in the rail matrix
    for char in plaintext:
        rail[row][col] = char
        col += 1

        if row == 0 or row == rails - 1:
            dir_down = not dir_down
        row += 1 if dir_down else -1

    # Read the matrix row-wise
    result = []
    for i in range(rails):
        for j in range(len(plaintext)):
            if rail[i][j] != '\n':
                result.append(rail[i][j])
    return ''.join(result)

def decrypt_rail_fence(ciphertext, rails):
    if rails == 1:
        return ciphertext

    # Create the rail matrix
    rail = [['\n' for _ in range(len(ciphertext))]
                  for _ in range(rails)]
    dir_down = None
    row, col = 0, 0

    # Mark the places with '*'
    for i in range(len(ciphertext)):
        if row == 0:
            dir_down = True
        if row == rails - 1:
            dir_down = False

        rail[row][col] = '*'
        col += 1

        row += 1 if dir_down else -1

    # Fill the rail matrix with ciphertext
    index = 0
    for i in range(rails):
        for j in range(len(ciphertext)):
            if rail[i][j] == '*' and index < len(ciphertext):
                rail[i][j] = ciphertext[index]
                index += 1

    # Read the matrix in zig-zag to reconstruct plaintext
    result = []
    row, col = 0, 0
    for i in range(len(ciphertext)):
        if row == 0:
            dir_down = True
        if row == rails - 1:
            dir_down = False

        if rail[row][col] != '\n':
            result.append(rail[row][col])
            col += 1

        row += 1 if dir_down else -1

    return ''.join(result)

def main():
    plaintext = input("Enter the plaintext: ")
    rails = int(input("Enter the number of rails: "))

    ciphertext = encrypt_rail_fence(plaintext, rails)
    print(f"Encrypted (Ciphertext): {ciphertext}")

    decrypted = decrypt_rail_fence(ciphertext, rails)
    print(f"Decrypted (Plaintext): {decrypted}")

    # Testing with different rails
    print("\nTesting with rails 2, 3, 4:")
    for test_rails in [2, 3, 4]:
        ct = encrypt_rail_fence(plaintext, test_rails)
        pt = decrypt_rail_fence(ct, test_rails)
        print(f"Rails: {test_rails} | Ciphertext: {ct} | Decrypted: {pt}")

if __name__ == "__main__":
    main()