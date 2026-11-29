from Crypto.Cipher import DES
from Crypto.Util.Padding import pad , unpad

# key must be 8 bytes long
key = b'ABCDEFGH'

# CREATE DES CIPHER
des = DES.new(key, DES.MODE_ECB)

#MESSAGE
message = input("Enter the message to encrypt:  ")
# encrypt the message
padded_text = pad(message.encode(), DES.block_size)
encryption_text = des.encrypt(padded_text)
print("Encrypted message: ", encryption_text)

# decrypt the message
decryption_text = unpad(des.decrypt(encryption_text), DES.block_size)
print("Decrypted message: ", decryption_text.decode())