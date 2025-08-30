i = 0

while i < 10:
    print(i)
    if(i == 3):
        break
    i += 1

# new code

i = 0

while i <= 5:
    if(i == 3):
        i += 1
        continue

    print(i)
    i += 1
