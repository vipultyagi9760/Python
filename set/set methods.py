collection = set()

collection.add(1)
collection.add(2)
collection.add(2)
collection.add("apnacollege")
collection.add(("vipul", "tyagi",21))

collection.remove(1)


print(collection)
print(len(collection))

collection.clear()

collection.pop()   # pop a random value
print(collection) 


# new code


set1 = {1, 2 , 3}
set2 = {2, 3 , 4}

print(set1.union(set2))
print(set1)
print(set2)


print(set1.intersection(set2))
print(set1)
print(set2)