import random

q = 353
alpha = 3

print(f"Prime number (q): {q}")
print(f"Primitive root (alpha): {alpha}")

XA = random.randint(1, q - 2)
print(f"USER A's private key (XA): {XA}")

XB = random.randint(1, q - 2)
print(f"USER B's private key (XB): {XB}")

YA = pow(alpha, XA, q)
print(f"USER A's public value (YA): {YA}")

YB = pow(alpha, XB, q)
print(f"USER B's public value (YB): {YB}")

KA = pow(YB, XA, q)
print(f"USER A's shared key (KA): {KA}")

KB = pow(YA, XB, q)
print(f"USER B's shared key (KB): {KB}")

if KA == KB:
    print(f"Key agreement successful! Shared key: {KA}")
else:
    print("Key agreement failed.")
