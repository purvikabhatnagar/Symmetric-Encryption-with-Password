from cryptography.fernet import Fernet
import base64
import hashlib

password = input("Enter password: ")

key = hashlib.sha256(password.encode()).digest() #change pass into strong form
key = base64.urlsafe_b64encode(key) #make key useable for encryption

fernet = Fernet(key) #lock tool is ready

with open("sample.txt", "rb") as file: 
    data = file.read() #taking data from memory

encrypted = fernet.encrypt(data) #File is locked (encrypting the data)

with open("sample.txt", "wb") as file:
    file.write(encrypted) #putting data back into the file

print("File encrypted")