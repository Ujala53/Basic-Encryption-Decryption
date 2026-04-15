text = input("Enter your message: ")
shift = 3

encrypted = ""
decrypted = ""

# Encryption
for char in text:
    if char.isalpha():
        if char.islower():
            encrypted += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            encrypted += chr((ord(char) - 65 + shift) % 26 + 65)
    else:
        encrypted += char

# Decryption
for char in encrypted:
    if char.isalpha():
        if char.islower():
            decrypted += chr((ord(char) - 97 - shift) % 26 + 97)
        else:
            decrypted += chr((ord(char) - 65 - shift) % 26 + 65)
    else:
        decrypted += char

print("\nEncrypted Text:", encrypted)
print("Decrypted Text:", decrypted)
