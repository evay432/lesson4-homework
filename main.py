
class Tvarina:
    def __init__(self, name, age, sound):
        self.name = name
        self.age = age
        self.sound = sound
    def say(self):
        print(self.name, "каже:", self.sound)
    def info(self):
        print("Ім'я:", self.name, "| Вік:", self.age)

class Sobaka(Tvarina):
    def __init__(self, name, age):
        super().__init__(name, age, "Гав-гав")

class Kit(Tvarina):
    def __init__(self, name, age):
        super().__init__(name, age, "Мяу")


dog = Sobaka("Бодя", 3)
cat = Kit("Соня", 2)
dog.say()
cat.say()
dog.info()
cat.info()


class Osoba:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def pokaz_info(self):
        print("Ім'я:", self.name, "| Вік:", self.age)

class Vodiy(Osoba):
    def __init__(self, name, age, license_number):
        super().__init__(name, age)
        self.license_number = license_number
    def pokaz_info(self):
        print("Ім'я:", self.name, "| Вік:", self.age, "| Посвідчення:", self.license_number)


person = Osoba("Олег", 25)
driver = Vodiy("Марія", 30, "AB123456")
person.pokaz_info()
driver.pokaz_info()
