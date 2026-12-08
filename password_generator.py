
import secrets
import string

print("===== PASSWORD GENERATOR =====")

try:
    length = int(input("Enter password length: "))

    if length < 8:
        print("Password length must be at least 8 characters.")

    elif length > 128:
        print("Maximum password length is 128.")

    else:
        characters = (
            string.ascii_letters
            + string.digits
            + string.punctuation
        )

        password = ''.join(
            secrets.choice(characters)
            for _ in range(length)
        )

        print("\nYour generated password is:")
        print(password)

except ValueError:
    print("Please enter a valid number.")
  
