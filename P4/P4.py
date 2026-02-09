import random
import string
from collections import Counter
import matplotlib.pyplot as plt

# 1. Generate a random substitution key
def generate_key():
    letters = list(string.ascii_uppercase)
    shuffled = letters.copy()
    random.shuffle(shuffled)
    return dict(zip(letters, shuffled))

# Reverse mapping for decryption
def invert_key(key):
    return {v: k for k, v in key.items()}

# 2. Encryption
def encrypt(plaintext, key):
    ciphertext = ''
    for char in plaintext.upper():
        if char in key:
            ciphertext += key[char]
        else:
            ciphertext += char
    return ciphertext

# 3. Decryption with real key
def decrypt(ciphertext, key):
    plaintext = ''
    for char in ciphertext:
        if char in key:
            plaintext += key[char]
        else:
            plaintext += char
    return plaintext

# 4. Frequency analysis
def frequency_analysis(ciphertext):
    counter = Counter([c for c in ciphertext if c.isalpha()])
    return counter

# 5. Guess key from frequency order
def guess_key(ciphertext):
    english_freq_order = "ETAOINSHRDLCUMWFGYPBVKJXQZ"
    freq_counter = frequency_analysis(ciphertext)
    sorted_cipher_letters = [pair[0] for pair in freq_counter.most_common()]

    guessed_mapping = {}
    for i, letter in enumerate(sorted_cipher_letters):
        if i < len(english_freq_order):
            guessed_mapping[letter] = english_freq_order[i]

    return guessed_mapping

# 6. Word match scoring
def word_match_score(text, wordlist):
    words = text.split()
    return sum(1 for w in words if w.lower() in wordlist)

# 7. Plot frequency distribution
def plot_frequency(ciphertext):
    freq = frequency_analysis(ciphertext)
    letters, counts = zip(*sorted(freq.items()))
    plt.bar(letters, counts)
    plt.title("Ciphertext Letter Frequency")
    plt.xlabel("Letters")
    plt.ylabel("Frequency")
    plt.show()

# Main execution
if __name__ == "__main__":
    # Sample input
    plaintext = "HELLO WORLD. THIS IS A SECRET MESSAGE."
    
    # Generate real key
    real_key = generate_key()
    inv_key = invert_key(real_key)

    # Encrypt
    ciphertext = encrypt(plaintext, real_key)
    print("Ciphertext:", ciphertext)

    # Decrypt with real key
    recovered = decrypt(ciphertext, inv_key)
    print("Recovered Plaintext:", recovered)

    # Frequency analysis + guessed key
    guessed_mapping = guess_key(ciphertext)
    guessed_plaintext = ""
    for c in ciphertext:
        if c in guessed_mapping:
            guessed_plaintext += guessed_mapping[c]
        else:
            guessed_plaintext += c

    print("Guessed Plaintext:", guessed_plaintext)
    print("Guessed Key Mapping:", guessed_mapping)

    # Word matching
    common_words = {"the", "this", "is", "a", "secret", "message", "hello", "world"}
    score = word_match_score(guessed_plaintext, common_words)
    print("Matched Words Count:", score)

    # Plot frequency distribution
    plot_frequency(ciphertext)

    # Show real key vs guessed key
    print("\nReal Key:", real_key)
    print("Inverted (for decryption):", inv_key)
    print("Guessed Key (from frequency):", guessed_mapping)
