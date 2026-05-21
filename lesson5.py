#Классы
#Json - формат обмена данными между языками программирования
#Object - обект, который может содержать данные и функции
#Class - шаблон для создания обектов
#Init - конструктор класса, который вызывается при создании обекта
#self - ссылка на текущий обект


# user = {
#     "name": "Sanjarbek",
#     "age": 20
# }

# class Test:
#     def init(self):
#         print("Hello World")


# user1 = Test()


# class User:
#     def init(self, name, age):
#         self.name = name
#         self.age = age


# class User:
#     def __init__(self,name,age,job):
#         self.name = name
#         self.age = age
#         self.job = job
# a = User(name = "Ariet" ,age = 13,job = "programing")
# with open("User.txt","w") as f:
#     f.write(f"{a.name,a.age,a.job}")


# Написать класс Prodcut:
# c сообщением Привет продукт
# Mountain  = привет Гора
# Питон = Привет Ученики
# class Prodcut:
#     def __init__(self):
#         print("привет Гора")
# Prodcut()


# class Python:
#     def __init__(self):
#         print("Привет Ученики")
# Python()


# class User:
#     def __init__(self,name,age,job):
#         self.name = name
#         self.age = age
#         self.job = job
# a = User(name = "Ariet" ,age = 13,job = "programing")
# with open("User.txt","w") as f:
#     f.write(f"{a.name,a.age,a.job}")

# Написать класс Product в котором имеется два аргумента name="Алма", price=100 и написать внутри product.txt
# Написать класс Mountains в котором имеется два аргумента place="Kyrgysztan", weight="3000km" и написать внутри mountains.txt
# Написать класс Python в котором имеется два аргумента name="Nurs", age="23" и написать внутри students.txt
# class Product:
#     def __init__(self,name,price,weight,age):
#         self.name = name 
#         self.price = price
#         self.price = price
#         self.weight = weight
#         self.name = name
#         self.age = age
# a = Product(name = "Apple",price = 100,weight = "Nurs",age = 23,)
# b = Product(name = "Nurs",age = 23,price = "Kyrgysztan", weight = "3000km")
# r = Product(price = "Kyrgysztan", weight = "3000km",name = "Nurs",age = 23)
# with open("product.txt", "w") as f:
#     f.write(f"{a.name,a.age}\n{b}\n{r} ")

# class Mountains:
#     def __init__(self,price,weight):
        # self.price = price
        # self.weight = weight
# a = Mountains(price = "Kyrgysztan", weight = "3000km")
# with open("mountains.txt", "w") as f:
#     f.write(f"{a}")

# class Python:
#     def __init__(self,name,age):
        # self.name = name
        # self.age = age
# a = Python(name = "Nurs",age = 23)
# with open("python.txt", "w") as f:
#     f.write(f"{a}")