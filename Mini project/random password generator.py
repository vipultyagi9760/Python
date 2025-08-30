import random
import string

pass_len = int(input("enter your pass length : "))
charValues = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(pass_len):
    password += random.choice(charValues)

print("your random password is :", password)


# in list comprehension format 


import random
import string

pass_len = int(input("enter your pass length : "))
charValues = string.ascii_letters + string.digits + string.punctuation

password = "".join([random.choice(charValues) for i in range(pass_len)])
print("your random password is : ", password) 