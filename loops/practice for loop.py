# print the element of the list using for loop

list = [1,4,9,16,25,36,49,64,81,100]

for el in list:
    print(el)



# search for a number x in this tuple using for loop

tup = (1,4,9,16,25,36,49,64,81,100)
x = int(input("enter number : "))
idx = 0

for el in tup:
    if(el == x):
        print("number found at idx :",idx)
        break
    idx += 1



# print numbers from 0 to 100

for i in range(101):
    print(i)
    


# print numbers from 100 to 1


for i in range(100,0,-1):
    print(i)



# print the multiplication table of number n

n = int(input("Enter number : "))

for i in range(1,n+1):
    print(i*n)


# WAP to find the factorial of first n numbers

n = int(input("enter number : "))

fact = 1

for i in range(n):
    fact = fact * n
    print(fact)
    n -= 1



# print sum of first n terms

n = int(input("enter number : "))

sum = 0

for i in range(1, n+1):
    sum += i

print("total sum : ",sum)