# store following word meanings to a dictionary

dict = {
    "cat" : "a small animal", 
    "table" : ["a piece of furniture", "list of facts and figures"]
    
}  

print(dict)



# you are given a list of subjects for students. assume 1 classroom is required for 1 subject. How many classrooms are needed by all students.


list = {
    "python", "java", "C++", "python", "javascript","python", "java", "C++", "C"
}

print("Class needed by students are : ", len(list))


# WAP to enter marks of 3 subjects from the user

x = int(input("enter phy : "))
y = int(input("enter chem : "))
z = int(input("enter math : "))

dict = {}

dict.update({"phy" : x})
dict.update({"chem" : y})
dict.update({"math" : z})

print(dict)


# figure out a way to store 9 and 9.0 as separate values in a set

set = {
    ("float" ,9.0),
    ("int", 9)
    }

print(set)