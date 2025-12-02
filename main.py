import hashlib

username = ""
Hassword = ""

def login():
    global Hassword, username
    percobaan = 1   # RESET tiap login

    if username == "":
        print("Silakan sign up terlebih dahulu!\n")
        return

    while percobaan <= 3:
        Username = input("Enter your username: ")
        Password = input("Enter your password: ")
        Password = hashlib.sha256(Password.encode()).hexdigest()

        if Username == username and Password == Hassword:
            print("Login successful!\n")
            return
        else:
            print("Access denied")
            print(f"Percobaan {percobaan}/3\n")
            percobaan += 1

    print("Too many failed attempts. Exiting.\n")


def sign_up():
    global username, Hassword

    while True:
        username = input("Choose a username: ")
        password = input("Choose a password: ")

        if len(password) < 6:
            print("Password minimal 6 karakter!\n")
        else:
            Hassword = hashlib.sha256(password.encode()).hexdigest()
            print("Sign up successful! You can now log in.\n")
            break


while True:
    choice = input("""Welcome to the secure system.
1. Login
2. Sign up
3. Exit
>>> """)

    if choice == "1":
        login()

    elif choice == "2":
        sign_up()

    elif choice == "3":
        print("Exiting the program.")
        break

    else:
        print("Pilihan tidak valid!\n")
