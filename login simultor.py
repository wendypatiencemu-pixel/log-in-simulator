# Correct username and password
correct_username = "admin"
correct_password = "1234"

# Ask the user for input
username = input("Enter your username: ")
password = input("Enter your password: ")

# Check the login details
if username == correct_username and password == correct_password:
    print("Login successful! Welcome.")
else:
    print("Invalid username or password.")