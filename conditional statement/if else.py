light = input("light : ")

if(light == "red"):
    print("stop")

elif(light == "yellow"):
    print("wait")

elif(light == "green"):
    print("go")

else:
    print("light is broken")



# new code

a = int(input("marks : "))

if(a >= 90):
    print("A grade")

elif(a >= 81 and a < 90):
    print("B grade")

elif(a >=71 and a< 80):
    print("C grade")

else:
    print("fail")