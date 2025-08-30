# WAP to ask the user to enter name of their 3 fav movies and store them in a list

movies = []

movie1 = input("Enter first movie : ")
movie2 = input("Enter second movie : ")
movie3 = input("Enter third movie : ")

movies.append(movie1)
movies.append(movie2)
movies.append(movie3)

print(movies)
print(type(movies))


# WAP to check if a list contains a palindrome of elements.

list1 = [1, 2, 1]

copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1): 
    print("Palindrome")

else:
    print("Not palindrome")