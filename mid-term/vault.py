from caesar import decrypt, encrypt

#Constant variables
MINIMUM_KEY: int = 1
MAXIMUM_KEY: int =25
MAXIMUM_ATTEMPT: int = 3

def create_document(documents: list[dict],title: str,body: str,key: int,) -> dict:
    document: dict = {
        "id": len(documents) + 1,
        "title": title,
        "body": encrypt(body, key),
        "check": encrypt("CONTOSO-VAULT", key),
    }
    documents.append(document)

    return document

# Check if the key decrypts the document or not
def check_key(document: dict, key: int) -> bool:
    decrypted: str = decrypt(document["check"], key)
    if decrypted == "CONTOSO-VAULT":
        return True
    else:
        return False

# Search the document list for matching ID
def find_document(documents: list[dict], number: int) -> dict | None:
    for document in documents:
        if document["id"] == number:
            return document
    return None

if __name__ == "__main__":
    documents: list[dict] = []

    while True:

        print("1. Create")
        print("2. List")
        print("3. Read")
        print("4. Quit")
        choice: str = input("Choice: ")

        if choice == "1":

            title: str = input("Title: ")
            body: str = input("Body: ")
            key: int = int(input("Key: "))

            while key < MINIMUM_KEY or key > MAXIMUM_KEY:
                print("Key must be from 1 to 25.")
                key = int(input("Key: "))

            document: dict = create_document(documents, title, body, key)
            number: int = document["id"]
            print(f"Saved document {number}.")

        elif choice == "2":
            if len(documents) == 0:
                print("No documents.")

            else:
                for document in documents:
                    number = document["id"]
                    title = document["title"]
                    print(f"{number}. {title}")

        elif choice == "3":
            number = int(input("ID: "))
            availability: dict | None = find_document(documents, number)

            if availability != None:
                attempt: int = 0

                while attempt < MAXIMUM_ATTEMPT:
                    key = int(input("Key: "))

                    if check_key(availability, key):
                        body_text:str = decrypt(availability["body"], key)
                        print("Body:" , body_text)
                        break

                    print("Wrong key.")
                    attempt += 1

                if attempt == MAXIMUM_ATTEMPT:
                    print("Too many attempts.")
            else:
                print("No such document.")

        elif choice == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid choice.")
