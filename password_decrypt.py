from Crypto.Cipher import AES
from base64 import b64encode, b64decode
import json

key = "MyPass123dfrt123" # Static key for encryption
key_bytes = key.encode('utf-8') # Encode the key to bytes

try:
    with open("my_password.json", "r") as file_load:
            saved_values = json.load(file_load) # Load dictionary from JSON file
except FileNotFoundError:
    print("Password file not found. Please ensure file 'my_password.json' exists.")
    exit(1)

ciphertext_decrypt = b64decode(saved_values["ciphertext_password"]) # Assign saved and decoded cipher text to variable
iv_decrypt = b64decode(saved_values["password_iv"]) # Assign saved and decoded IV to variable

cipher_decrypt = AES.new(key_bytes, AES.MODE_CFB, iv=iv_decrypt) # Create AES cipher in CFB mode for decryption
decrypted_plaintext_bytes = cipher_decrypt.decrypt(ciphertext_decrypt) # Decrypt the cipher text bytes
decrypted_plaintext = decrypted_plaintext_bytes.decode('utf-8') # Decode decrypted bytes to string

# Loop to allow multiple password checks
while True:
    plaintext = input("Please enter your password to check (enter 'q' to quit): ") # Get user input for password
    # Exit loop if user wants to quit
    if plaintext.lower() == "q":
        break
    # Check if entered password matches decrypted plaintext
    if decrypted_plaintext == plaintext:
        print("Password match confirmed!\n")
        print("Entered password:", plaintext)
        print("Decrypted Plaintext:", decrypted_plaintext)
        break
    # If not matched, prompt user to try again
    else:
        print("Passwords NOT matched.\n")
        print("Entered password  :", plaintext)
        print("Decrypted password:", decrypted_plaintext)
        print("\nPlease try again!\n")  

