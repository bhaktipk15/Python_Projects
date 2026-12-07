import secrets
import string

length = int(input("Enter length of required password: "))
characters = string.ascii_letters + string.digits + string.punctuation

password = ''
for i in range(length):
    password = password + secrets.choice(characters)

print("Your generated password is: ", password)
                       

