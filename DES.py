# -*- coding: utf-8 -*-
"""
Created on Wed May 13 14:02:26 2026

@author: anamp
"""
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

# DES requires 8-byte key
key = b'ABCDEFGH'

# Create DES cipher object
des = DES.new(key, DES.MODE_ECB)

# Message
message = input("Enter message: ")

# Encryption
padded_text = pad(message.encode(), DES.block_size)

encrypted_text = des.encrypt(padded_text)

print("\nEncrypted Message:", encrypted_text)

# Decryption
decrypted_text = unpad(des.decrypt(encrypted_text), DES.block_size)

print("Decrypted Message:", decrypted_text.decode())