str = ("i am studying python from ApnaCollege")

print(str.endswith("ege")) 

print(str.capitalize())  

print(str.replace("o" , "a"))

print(str.find("python"))
print(str.find("q"))


print(str.count("from"))
print(str.count("o"))


# string function chaining

letter = '''
Dear <|Name|>,
You are selected!
<|Date|>
'''

print(letter.replace("<|Name|>", "Vipul").replace("<|Date|>", "19 Aug"))