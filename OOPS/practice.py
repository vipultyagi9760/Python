# create student class that take name and marks of 3 subjects as argument in constructor. Then create a method to print average.

class Student:

    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hii", self.name,"your avg score is : ", sum/3)

s1 = Student("vipul",[95,90,85])
s1.get_avg()
    

# create account class with 2 attribute - balance and account no.
# create method for debit,credit and printing the balance


class Account:

    def __init__(self, bal, acc):
        self.balance = bal
        self.account_no = acc

    # debit method

    def debit(self , amount):
        self.balance -= amount
        print("Rs.", amount , "was debited")
        print("total balance = ", self.get_balance())

    # credit method

    def credit(self , amount):
        self.balance += amount
        print("Rs.", amount , "was credited")
        print("total balance = ", self.get_balance())

    # print final balance method

    def get_balance(self):
        return self.balance

acc1 = Account(10000, 12345)
acc1.debit(1000)
acc1.credit(500)


# define a circle class to create a circle with radius r using the constructor
# define an Area() method of the class which calculate the area of the circle
# define a Perimeter() method of the class which allows you to calculate the perimeter of the circle

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return (22/7) * self.radius ** 2
        

    def peri(self):
        return (22/7) * self.radius * 2

cir1 = Circle(7)
print(cir1.area())
print(cir1.peri())


# define an employee class with attributes role, department & salary. this class also has a showDetails() method.
# create an Engineer class that inherits properties from employee and has additional attributes : name and age.

class Employee:
    def __init__(self, role, dept, sal):
        self.role = role
        self.dept = dept
        self.sal = sal

    def showDetails(self):
        print("role =",self.role)
        print("dept =", self.dept)
        print("sal =",self.sal)

class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("engineer", "IT", "50000")

eng1 = Engineer("vipul", 21)
eng1.showDetails()
print(eng1.name)


# create a class called order which stores item and its price.
# use dunder function __gt__() to convey that :
# order 1 > order 2 if price of order 1 > order 2

class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, odr2):
        return self.price > odr2.price


odr1 = Order("chips", 20)
odr2 = Order("tea", 15)
print(odr1 > odr2)


        
              
       