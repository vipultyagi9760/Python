
# ternary operator by value

food = input("food : ")

eat = "Yes" if food == "cake" else("no")

print(eat)



# new code ternary operator by statement

food = input("food : ")

print("sweet") if food == "cake" or food == "jalebi"  else print("not sweet") 




# new code clever if ternary operator


age = int(input("age : "))

vote = ("yes" , "no") [age < 18]

print(vote) 