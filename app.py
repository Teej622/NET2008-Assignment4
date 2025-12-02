# Simple Age Verification

while True:
    user_input = input("Enter your age: ")

    # Validate input
    if user_input.isdigit():
        user_age = int(user_input)
        break
    else:
        print("Please enter a valid number.\n")

# Age check
if user_age >= 16:
    print("You are old enough to drive.")
else:
    print("You are not old enough to drive.")



