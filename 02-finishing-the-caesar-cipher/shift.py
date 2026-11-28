# Kaneshwar - Note 02 Caesar Cipher

# Declare and initialise variables
ALPHABET_SIZE: int = 26
message: str = ""
key: int = 0
cipher_text: str = ""
plain_text: str = ""
character: str = ""
shifted: int = 0

# Read inputs
message = input("Message: ")
key = int(input("Key: "))

# Key msut be between 0 to 25 (Including 0 to 25)
if (0 <= key <= 25):

    #Encryption loop
    for character in message:

        #Encrypt UpperCase characters (A to Z)
        if "A" <= character <= "Z":
            shifted = ord(character) + key
            if shifted > ord("Z"):
                shifted -= ALPHABET_SIZE
            cipher_text += chr(shifted)

        #Encrypt LowerCase characters (a to z)
        elif "a" <= character <= "z":
            shifted = ord(character) + key
            if shifted > ord("z"):
                shifted -= ALPHABET_SIZE
            cipher_text += chr(shifted)

        # Non alphabetical characters wont be encrypted. They will be concatinated as it is.
        else:
            cipher_text += character

    #Decryption loop
    for character in cipher_text:

        # Decrypt UpperCase characters (A to Z)
        if "A" <= character <= "Z":
            shifted = ord(character) - key
            if shifted < ord("A"):
                shifted += ALPHABET_SIZE
            plain_text += chr(shifted)

        # Decrypt LowerCase characters (a to z)
        elif "a" <= character <= "z":
            shifted = ord(character) - key
            if shifted < ord("a"):
                shifted += ALPHABET_SIZE
            plain_text += chr(shifted)

        # Non alphabetical characters wont be decrypted. They will be concatinated as it is.
        else:
            plain_text += character

    # Display final outputs
    print("Ciphertext: " + cipher_text)
    print("Plaintext: " + plain_text)

    # Check whether both the encrypted and decrypted messages are the same or not
    assert plain_text == message, "Assertion Failed"

else:
    print("Invalid Key. Key must be between 0 to 25")
