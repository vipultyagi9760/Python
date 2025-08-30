# function to print average of 3 numbers

def calc_avg(a,b,c):
    sum = a+b+c
    avg = sum / 3
    print(avg)
    return avg

calc_avg(4,5,6) 


# WAF to print the length of a list (list is a parameter)

cities = ["delhi", "gurgaon","noida","pune"]

def print_len(list):
    print(len(list))


print_len(cities)


# WAF to print the elements of a list in a single line. (list is the parameter)


cities = ["delhi","gurgaon","noida","pune","mumbai"]

def print_ele(list):
    for item in list:
        print(item,end=" ")


print_ele(cities)
 

    


# WAF to find the factorial of n (n is the parameter)


def fact_num(n):
        fact = 1
        for i in range(1,n+1):
            fact *= i
        print(fact)
           

        
fact_num(5)


# WAF to convert USD to INR


def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val,"USD = ",inr_val,"INR")

converter(10)

# WAF to print if a number is odd or even

def check(n):
    if(n % 2 == 0):
        print("EVEN")

    else:
        print("ODD")

check(5)