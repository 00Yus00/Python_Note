class Dog:
    """一个表示狗的简单类"""

    def __init__(self, name, age, ):
        self.name = name
        self.age = age

    def bark(self, sound):
        print(f"{self.name}{sound}")


my_dog = Dog("Rex", 3)

print(my_dog.name, my_dog.age)

my_dog.bark("汪汪汪")
