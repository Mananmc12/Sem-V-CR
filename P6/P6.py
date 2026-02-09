import math
def encrypt_columnar_transposition(plaintext, keyword):
    plaintext = plaintext.replace(" ", "").upper()
    keyword = keyword.upper()
    col = len(keyword)
    row = math.ceil(len(plaintext) / col)
    padded_length = row * col
    plaintext += "X" * (padded_length - len(plaintext))
    grid = [list(plaintext[i:i+col]) for i in range(0, len(plaintext), col)]
    order = sorted(list(enumerate(keyword)), key=lambda x: x[1])
    ciphertext = ""
    for idx, _ in order:
        for r in range(row):
            ciphertext += grid[r][idx]
    return ciphertext
def decrypt_columnar_transposition(ciphertext, keyword):
    ciphertext = ciphertext.upper()
    keyword = keyword.upper()
    col = len(keyword)
    row = math.ceil(len(ciphertext) / col)
    order = sorted(list(enumerate(keyword)), key=lambda x: x[1])
    grid = [[''] * col for _ in range(row)]
    k = 0
    for idx, _ in order:
        for r in range(row):
            grid[r][idx] = ciphertext[k]
            k += 1
    plaintext = "".join("".join(r) for r in grid)
    return plaintext.rstrip("X") 
plaintext = "HELLO WORLD"
keyword = "ZEBRA"
ciphertext = encrypt_columnar_transposition(plaintext, keyword)
print("Ciphertext:", ciphertext)
decrypted = decrypt_columnar_transposition(ciphertext, keyword)
print("Decrypted:", decrypted)