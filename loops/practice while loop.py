# print no from 100 to 1

i = 100
while i >= 1:
    print(i)
    i -= 1

print("Loop Ended")

#print multiplication table of number n


i = 1
n = int(input("Enter no. : "))
while i <= 10:
    print(n*i)
    i +=1

print("table complete")


# print numbers in list using loops 

nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

idx = 0

while idx < len(nums):
    print(nums[idx])
    idx += 1

print("loop ended")



# search for a number x in a tuple using loop

tup = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

x = int(input("Enter number : "))
idx = 0

while print(tup.index(x)) == idx:
    print(idx)
    idx += 1

print("loop ended")

# or

tup = (1,4,9,16,25,36,49,64,81,100)
x = int(input("enter number"))

idx = 0
for el in tup:
    if(el == x):
        print("number found at index : ",idx)
    idx += 1


# WAP to find the sum of first n numbers


n = int(input("enter number : "))
i = 1
sum = 0

while i <= n:
    sum += i
    i += 1

print("sum of n terms is : ", sum)


# WAP to find the factorial of first n numbers

n = int(input("enter number : "))

fact = 1
i = 1

while i <= n:
    fact *= i
    i += 1

print("factorial is : ",fact)