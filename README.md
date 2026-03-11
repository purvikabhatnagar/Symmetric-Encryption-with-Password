# Password Based File Encryption using Python

## Project Overview

This project demonstrates **password-based symmetric encryption**.
Instead of storing a key in a file, the **user enters a password**.
The password is converted into a secure encryption key and used to encrypt or decrypt the file.

## Files in the Project

### `sample.txt`
The file that will be encrypted and decrypted.

### `encrypt.py`
Asks the user to enter a password and encrypts the file.

### `decrypt.py`
Asks the user to enter the same password and decrypts the file.

## How It Works
1. User enters a password
2. Python converts the password into a secure key using hashing
3. The key encrypts the file
4. To decrypt, the same password must be entered
5. If the password is incorrect, decryption fails

## Installation
Install the required library:
pip install cryptography

## Running the Project

Encrypt the file:
python encrypt.py

Decrypt the file:
python decrypt.py

## Important Notes

1. The **same password must be used for encryption and decryption**
2. If the password is forgotten, the file **cannot be recovered**
3. The password is converted into a secure key using **SHA-256 hashing**

## Concept Learned

1. Password based encryption
2. Hashing
* Key generation from password
* File encryption using Python
