# Kaneshwar - Note 03 Caesar Cipher

# Declare and initialise variables
ALPHABET_SIZE: int = 26
cipher_text: str = ""
plain_text: str = ""
message: str = ""
key: int = 0
key_input: str = ""

#Functions to shift a character by key value
def shift_char(character: str, key: int) -> str:
    shifted: int = 0
    position: int = 0
    shifted_position: int = 0

    #Encrypt lowerCase characters (A to Z)
    if character.isupper() and character.isalpha():
        position = ord(character) - ord("A")
        shifted_position = (position + key) % ALPHABET_SIZE
        shifted = ord("A") + shifted_position
        return chr(shifted)
   
     #Encrypt LowerCase characters (a to z)
    elif "a" <= character <= "z":
        shifted = ord(character) + key
        if shifted > ord("z"):
            shifted -= ALPHABET_SIZE
        if shifted < ord("a"):
            shifted += ALPHABET_SIZE
        return chr(shifted)
    
    # Non alphabetical characters wont be encrypted. They will be concatinated as it is.
    else:
        return character

#Function to encrypt and decrypt the message
def encrypt(message: str, key: int) -> str:
    cipher_text: str = ""
    for character in message:
        cipher_text += shift_char(character, key)
    return cipher_text

def decrypt(ciphertext: str, key: int) -> str:
    return encrypt(ciphertext, -key)

# Read inputs
message = input("Message: ")
key_input = input("Key: ")

# Call functions and get the encrypted and decrypted messages
cipher_text = encrypt(message, int(key_input))
plain_text = decrypt(cipher_text, int(key_input))

# Display final outputs
print("Ciphertext: " + cipher_text)
print("Plaintext: " + plain_text)

# Check whether both the encrypted and decrypted messages are the same or not
assert plain_text == message, "Assertion Failed"