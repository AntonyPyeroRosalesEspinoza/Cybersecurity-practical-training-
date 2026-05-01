import string
import random

#Enter your password
length = int(input("Enter the password length: "))

#contains all ASCII characters for a password
characters = string.ascii_letters + string.digits + string.punctuation

#1. Choose only one of the characters 2. Repeat this process according to the length mentioned earlier
password = "".join(random.choice(characters) for i in range(length) )

#Print the answer
print("The generated password is: " + password)

