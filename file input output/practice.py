# create a new file "practice.txt" using python. Add the following data in it:


# f = open("practice.txt","a")    # we can also create this file by "with"
# f.write("Hii everyone")
# f.write("\nwe are learning file I/O")
# f.write("\nusing Java.")
# f.write("\nI like programming in Java")

# f.close()


# WAF that replace all occurrances of "Java" with "python in above file"


# with open("practice.txt","r") as f:
#     data = f.read()

# new_data = data.replace("Java","python")
# print(new_data)

# with open("practice.txt","w") as f:
#     f.write(new_data)


# search if learning is exist in this file or not

# def check_for_word():
    
#     word = "learning"
#     with open("practice.txt","r") as f:
#         data = f.read()
#         if(data.find(word) != -1 ):
#             print("found")

#         else:
#             print("not found")

# check_for_word()


# WAF to found in which line of the file does the word "learning" occur first. Print-1 if word not found.

# def check_for_line():

#     word = "learning"
#     data = True
#     line_no = 1
#     with open("practice.txt","r") as f:
#         while data:
#             data = f.readline()
#             if (word in data):
#                 print(line_no)
#                 return
#             line_no += 1

#     return -1

# print(check_for_line())



# from a file containing numbers separated by comma, print the count of even numbers.

count = 0

with open("numbers.txt","r") as f:
    data = f.read()
    print(data)

    nums = data.split(",")
    for val in nums:
        if(int(val) % 2 == 0):
            count += 1


print(count)

