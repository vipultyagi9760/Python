class student:
    college_name = "ABC college"

    def __init__(self , name, marks):
        self.name = name
        self.marks = marks
        print("adding new student in database..")

    def welcome(self):
        print("welcome student,", self.name)

    def get_marks(self):
        return self.marks
        

s1 = student("karan", 97)
s1.welcome()
print(s1.get_marks())