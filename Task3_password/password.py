import random
import string

len = int(input("Enter the length of passsword:"))
password = ""
chars = string.ascii_letters + string.digits + string.punctuation

for i in range(len):
    password += random.choice(chars)


print(password)
