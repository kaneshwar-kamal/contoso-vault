# num = ord("C")
# print((num) + 3)

# print("")

# lettter = chr(67)
# print(lettter)

# name = "KANESHWAR"
# code_name = ""


# for i in name:
#     print(ord(i))

# fname = input("Enter your name:")
# print(fname)
# print(type(fname))

# age = int(input("Enter your name:"))
# print(type(age))
# print(age)

# Type hinting
# fname:str= input("Enter your name:")
# print(fname)
# print(type(fname))

# age:int = input("Enter your name:")
# print(type(age))
# print(age)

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
    else:
        plaintext += character

print(plaintext)

assert plaintext == message, "failed"

