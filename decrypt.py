from cryptography.fernet import Fernet
import base64
import hashlib

password = input("Enter password: ")

key = hashlib.sha256(password.encode()).digest()
key = base64.urlsafe_b64encode(key)

fernet = Fernet(key)

try: #try to do this
    with open("sample.txt", "rb") as file:
        encrypted_data = file.read()
    decrypted = fernet.decrypt(encrypted_data)
    
    with open("sample.txt", "wb") as file:
        file.write(decrypted)
    print("File decrypted")

except: #something went wrong do this
    print("Incorrect password")