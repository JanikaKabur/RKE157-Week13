class Animal:
    def __init__(self, pet_name):
        self.name = pet_name
        self.ears = 2
        self.legs = 4

class Cat(Animal):
    def __init__(self, cat_name):
        super().__init__(cat_name)
        self.hunger = 0

    def meow(self):
        print(f"{self.name}: Meow!")

    def sleep(self):
        print(f"{self.name} is sleeping....")

        self.hunger = self.hunger + 1

        if self.hunger >= 10:
            print(f"{self.name} wakes up hungry!")
            self.meow()

    def hiss(self):
        print(f"{self.name}: Hisss!")

    def cat_sees(self, animal):
        if isinstance(animal, Dog):
            self.hiss()
        else:
            self.meow()

class Dog(Animal):
    def __init__(self, dog_name):
        super().__init__(dog_name)

    def bark(self):
        print(f"{self.name}: Woof!")
