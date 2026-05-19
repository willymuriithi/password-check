# Correct password
correct_password = "@Testpassword123"

# Ask user for password
password = input("Enter password: ")

# Check if password is correct
if password == correct_password:
    print("Access granted")
else:
    print("Wrong password")