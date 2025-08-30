student = {
    "name" : "vipul",
    "subjects" : {
        "phy" : 97,
        "chem" : 95,
        "math" : 98,
    }

}

print(student.keys())
print(list(student.keys()))
print(len(student))


print(student.values())
print(list(student.values()))

print(student.items())
print(list(student.items()))


print(student["name"])
print(student.get("name"))

student.update({"city" : "meerut"})
print(student)