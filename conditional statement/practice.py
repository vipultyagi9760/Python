# WAP to check if a number entered by a user is odd or even

num = int(input("Enter no. : "))

if(num % 2 == 0):
    print("Number is even")

else:
    print("Number is odd")



# WAP to find greatest of 3 numbers entered by the user


a = int(input("Enter first no. : "))
b = int(input("Enter second no. : "))
c = int(input("Enter third no. : "))

if(a > b and a > c):
    print("a is greatest")

elif(b > c):
    print("b is greater")

else:
    print("c is greater")




# WAP to check if a number is multiple of 7 or not

num = int(input("Enter no. : "))

if(num % 7 == 0):
    print("It is a multiple of 7")

else:
    print("It is not a multiple of 7")