# Зачем нужно ООП?
# Повторное использование кода (DRY): 
# Создав класс один раз, можно создавать тысячи объектов.
# Структурированность: Код становится понятнее, объекты «знают» свои данные и методы.
# Удобство поддержки: Легко изменять логику конкретного объекта, не ломая всю программу.

# class Car:
#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color

#     def drive(self):
#         print(f"{self.color} {self.brand} едет")


# class ElectroCar(Car):
#     def __init__(self, brand, color, battery):
#         self.brand = brand
#         self.color = color
#         self.battery = battery

#     def charge(self):
#         print(f"{self.brand} заряжается")

# car1 = ElectroCar("Tesla", "Белая", "100kWh")
# car1.drive()
# car1.charge()



#  Задание: Создать класс Truck (Грузовик), который наследуется от Car.
#  Особенность: Добавить атрибут max_load (максимальный груз) и метод load_cargo(), который выводит сообщение: «Грузовик загружен на X тонн

# class Truck(Car):
#     def __init__(self,brand, color, max_load ):
#         self.brand = brand
#         self.color = color
#         self.max_load = max_load

#     def load_cargo(self):
#         print(f"Грузовик загружен на {self.max_load} тонн")

# car1 = Truck("Tesla", "Белая", "2t")
# car1.load_cargo()






class Animal:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def make_sound(self):
        print(f"{self.color} {self.name} издает звук")


class Dog(Animal):
    def __init__(self, name, color, breed):
        self.name = name
        self.color = color
        self.breed = breed


    def run(self):
        print(f"{self.name} бежит")

dog1 = Dog("Шарик", "Черный", "Овчарка")
dog1.make_sound()
dog1.run()


class Cat(Animal):
    def __init__(self, name, color, breed, sleep):
            self.name = name
            self.color = color
            self.breed = breed
            self.sleep = sleep
    def cat(self):
         print(f"{self.name} спит")

cat1 = Cat("Cat", "Черный", "Овчарка", "спит")
cat1.make_sound
cat1.cat()
