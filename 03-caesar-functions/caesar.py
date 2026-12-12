# Kaneshwar - Note 02 Caesar Cipher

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

    #Encrypt uowerCase characters (A to Z)
    if "A" <= character <= "Z":
        shifted = ord(character) + key
        if shifted > ord("Z"):
            shifted -= ALPHABET_SIZE
        if shifted < ord("A"):
            shifted += ALPHABET_SIZE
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

