# RSA Algorithm

p = 3
q = 7

# Calculate n
n = p * q

# Calculate Euler Totient
phi = (p - 1) * (q - 1)

# Choose public key
e = 5

# Choose private key
d = 5

# Message
msg = int(input("Enter message: "))

# Encryption
cipher = (msg ** e) % n

print("\nEncrypted message =", cipher)

# Decryption
plain = (cipher ** d) % n

print("Decrypted message =", plain)