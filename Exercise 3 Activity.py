# Exercise 3 (Finals): File + Error Handling
#Glenn Roi Waminal
try:
    #Ask the user to enter Username and Age
    username = input("Enter Username: ")
    age = input("Enter Age: ")

    #Error Handling - Check if age is a valid number
    age = int(age)

    #If input is valid:
    # a. Save the data in users.txt
    # b. Format: Username - Age
    file = open("users.txt", "a")
    file.write(f"{username} - {age}\n")
    file.close()

    #Display all saved users from the file
    print("\n--- All Saved Users ---")
    file = open("users.txt", "r")
    print(file.read())
    file.close()

#Handle possible errors
except ValueError:
    print("Error: Age must be a number!")
except FileNotFoundError:
    print("Error: FileNotFoundError")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

#Always display
print("System complete.")