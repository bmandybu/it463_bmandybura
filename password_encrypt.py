from Crypto.Cipher import AES
from base64 import b64encode, b64decode
import json

plaintext = input("Please enter your password: ") # Get user input for password
plaintext_bytes = plaintext.encode('utf-8') # Encode the input to bytes

key = "MyPass123dfrt123" # Static key for encryption
key_bytes = key.encode('utf-8') # Encode the key to bytes

cipher_encrypt = AES.new(key_bytes, AES.MODE_CFB) # Create AES cipher in CFB mode

cipher_text_bytes = cipher_encrypt.encrypt(plaintext_bytes) # Encrypt the plaintext bytes
cipher_password = b64encode(cipher_text_bytes).decode('utf-8') # Encode cipher text to base64

iv_bytes = cipher_encrypt.iv # Get the initialization vector IV for saving
iv = b64encode(iv_bytes).decode('utf-8') # Encode IV to base64 string for saving

values_to_save = {"ciphertext_password": cipher_password, "password_iv": iv} # Save cipher text and IV to dictionary

print("This is your cipher password:", cipher_password)
print("This is your password IV:", iv)

with open("my_password.json", "w") as file_to_store:
    json.dump(values_to_save, file_to_store) # Write dictionary to JSON file
print("Successfully saved encrypted password and IV to my_password.json") # Confirmation message
