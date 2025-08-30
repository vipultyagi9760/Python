class Person:
    __name = "anonymous"

    def __hello():
        print("hello person!")

p1 = Person()
print(p1.__name)

print(p1.__hello())


# new code

class Person:
    __name = "anonymous"

    def __hello(self):
        print("hello person!")

    def welcome(self):
        self.__hello()


p1 = Person()
print(p1.welcome())
