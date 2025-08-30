class student:

    def __init__(self , fullname):
        self.name = fullname
        print("adding new student in database..")
        

s1 = student("karan")
print(s1.name)

s2 = student("arjun")
print(s2.name)

# new code

class student:
    college_name = "ABC college"

    def __init__(self , name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in database..")
        

s1 = student("karan", 97)
print(s1.name, s1.marks)

s2 = student("arjun", 89)
print(s2.name, s1.marks)