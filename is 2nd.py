# -*- coding: utf-8 -*-
"""
Created on Wed May 13 00:45:55 2026

@author: anamp
"""
message = input("Enter message: ")
key = int(input("Enter key: "))

cipher = ""

# Encryption
for col in range(key):

    pointer = col

    while pointer < len(message):

        cipher = cipher + message[pointer]

        pointer = pointer + key

print("\nEncrypted message:", cipher)

# Decryption
plain = [""] * key

col = 0
row = 0

for ch in cipher:
    
    plain[col] = plain[col] + ch
    
    col = col + 1

    if col == key:
        col = 0
        row = row + 1

decrypted = ""

for text in plain:
    decrypted = decrypted + text

print("Decrypted Message:", decrypted)