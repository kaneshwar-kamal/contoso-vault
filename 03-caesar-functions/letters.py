# Kaneshwar - Note 3.

#Function to count the number of letters in the message
def count_letters(message: str) -> int:
    count : int = 0
    for character in message:
        if "A" <= character <= "Z" or "a" <= character <= "z":
            count += 1
    return count
                
message: str = input("Message: ")
count: int = count_letters(message)
print("Letters: " + str(count))