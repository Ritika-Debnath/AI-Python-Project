import random 
import string

passwords = {}

# THis try-except block is used to handle the case where the password.txt file does not exist yet. 
# If it does exist, it reads the contents and populates the passwords dictionary with website-password pairs.
try:       
    with open("password.txt", "r") as file:
        for line in file:
            websites, pwd = line.strip().split(":")
            passwords[websites] = pwd
except:
    pass


# Function to generate passwords:
def generate_password():
    chars = string.ascii_letters + string.digits + "@$%^&*!"
    password = "".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("\n------PASSWORD MANAGER------")
    print("1. Save password")
    print("2. View passwords")
    print("3. Generate password")
    print("4. Exit")

    choise = input("Enter your choise: ")

    # 1. Save Password:-
    if choise == "1":
        website = input("Enter Website: ")
        pwd = input("Enter Password: ")
        
        passwords[website] = pwd

    # This will open the `password.txt` file in append mode and write the website and password to it.
        with open("password.txt", "a") as file:     
            file.write(f"{website}:{pwd}\n")
        print("SAVED!")

    # 2. View passwords
    elif choise == "2":
        if not passwords:
            print("No Data")
        else:
            for website, pwd in passwords.items():
                print(website, ":", pwd)

    # 3. Generate password:-
    elif choise == "3":
        print("Generated Password: ", generate_password())

    # 4. Exit
    elif choise == "4":
        print("Exiting....")
        break
    
    else:
        print("In-valid input!")



