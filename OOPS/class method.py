class Person:
    name = "anonymous"

    # def changeName(obj, name):
    #   self.__class__.name = "rahul"

    @classmethod
    def changeName(cls, name):
        cls.name = name 

p1 = Person()
p1.changeName("vipul tyagi")
print(p1.name)
print(Person.name)