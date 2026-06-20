from encrypt import encrypt
from decrypt import decrypt


while True:

    print("\n===== CUSTOM ENCRYPTION SYSTEM =====")

    print("1. Encrypt Message")

    print("2. Decrypt Message")

    print("3. Exit")

    choice = input("\nEnter your choice: ")


    if choice == "1":

        message = input("Enter message: ")

        key = int(input("Enter key (1-25): "))

        encrypted = encrypt(message, key)

        print("\nEncrypted Message:")

        print(encrypted)

        with open("encrypted_message.txt", "w") as file:

            file.write(encrypted)

        print("\nEncrypted message saved to encrypted_message.txt")


    elif choice == "2":

        encrypted = input("Enter encrypted message: ")

        key = int(input("Enter key: "))

        decrypted = decrypt(encrypted, key)

        print("\nDecrypted Message:")

        print(decrypted)


    elif choice == "3":

        print("\nThank You!")

        break


    else:

        print("\nInvalid Choice")