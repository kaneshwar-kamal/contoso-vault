ALPHABET_SIZE = 26

message: str = input("Enter a message:")
key: int = int(input("Enter a key:"))

ciphertext = ""

#Encryption loop
for character in message:

    if "A" <= character <= "Z":
        shifted = ord(character) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        ciphertext += chr(shifted)
    elif "a" <= character <= "z":
            shifted = ord(character) + key
            if shifted > ord("z"):
                shifted -= ALPHABET_SIZE
            ciphertext += chr(shifted)
    else:
        ciphertext += character

print(ciphertext)

plaintext = ""

#Decryption loop
for character in ciphertext:

    if "A" <= character <= "Z":
        shifted = ord(character) - key
        if shifted < ord("A"):
            shifted += ALPHABET_SIZE
        plaintext += chr(shifted)
    if "a" <= character <= "z":
            shifted = ord(character) - key
            if shifted < ord("a"):
                shifted += ALPHABET_SIZE
            plaintext += chr(shifted)
    else:
        plaintext += character

print(plaintext)

#assert plaintext == message, "Assertion Failed"
