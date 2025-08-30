f = open("E:\python\demo.txt","r")

data = f.read()
print(data)
print(type(data))
f.close()

# new code

f = open("E:\python\demo.txt","r")

data = f.read(5)
print(data)
f.close()

# new code


f = open("E:\python\demo.txt","r")

line1 = f.readline()
print(line1)

line2 = f.readline()
print(line2)

line3 = f.readline()
print(line3)

f.close()


# new code


f = open("E:\python\demo.txt","w")

f.write("i want to learn java")
f.close()


# new code

f = open("E:\python\demo.txt","a")

f.write("\nnow i want to learn C")
f.close()


# new code

f = open("sample.txt","w")
f.close()


# new code

f = open("E:\python\demo.txt","r+")
f.write("abc")
print(f.read())
f.close()


# new code

f = open("E:\python\demo.txt","w+")
print(f.read())
f.close()


# new code

with open("E:\python\sample.txt","r") as f:
    data = f.read()
    print(data)


# new code

import os
os.remove("sample.txt")