# OOP (Объектно-Ориентированное Программирование) в Python — это способ организации кода,
# при котором программа строится вокруг «объектов», а не функций.
# Объект объединяет в себе данные (характеристики) и действия (функции) над ними.


# Ключевые понятия:
# Class: Это чертеж, форма для печенья или шаблон.
# Например, класс Car описывает, что у всех машин есть марка и цвет.


# Объект : Это конкретное печенье, созданное по форме.
# Например, красный Toyota — это объект класса Car.


# Аргументы: Характеристики объекта (цвет, скорость, имя).


# class Car:

#     def __init__(self, brand, color):
#         self.brand = brand
#         self.color = color

#     def drive(self):
#         print(f'{self.color} {self.brand} едет по городу')

#     def stop(self):
#         print(f'{self.color} {self.brand} стоит дома')

#     def fly(self):
#         print(f'{self.color} {self.brand} может летать')


# car1 = Car("Toyota", "Красная")
# car2 = Car("BMW", "Черная")
# car3 = Car("Санжарбек", "Решил математическую задачу")
# car4 = Car("Airplane","белый")


# car1.drive()
# car2.stop()
# car4.fly()


# class Mbank:
#     def __init__(self, balance, nurs_amount):
#         self.balance = balance
#         self.nurs_amount = nurs_amount
        
#     def deposit(self):
#         a = self.balance + self.nurs_amount
#         b = self.nurs_amount - self.nurs_amount
#         print("Ваш баланс:", a)
#         print("Баланс Нурсултана:", b)


#     def withdraw(self):
#         g = self.nurs_amount - 500
#         f = self.nurs_amount - g
#         print("Баланс Нурсултана:", f)


# izabek = Mbank(balance=1000, nurs_amount=1000)
# izabek.deposit()
# izabek.withdraw()


# class Obank:
#     def __init__(self, balance, ariet_amount, sanjar_amount):
#         self.balance = balance
#         self.ariet_amount = ariet_amount
#         self.sanjar_amount = sanjar_amount


    # def deposit(self):
    #     a = self.balance + self.ariet_amount
    #     b = self.balance - self.ariet_amount
    #     if a < b:
    #         print("Баланс не дасточно")
    #     else:
    #         print("успешно")


    # def withdraw(self):
    #     c = self.balance - 500
    #     d = self.sanjar_amount + c
    #     if c < 500:
    #         print("баланс должен не меене 500")
    #     else:
    #         print("перевод успешно",d)
            



    # def pay_online_course(self,a_amount):
    #     self.a_amount = a_amount
    #     w = self.ariet_amount - a_amount
    #     print("на курсе оплаченно: ",a_amount)
    #     print("осталось",w)


# r = Obank(balance=1000, ariet_amount=10000, sanjar_amount=0)
# r.deposit()
# r.withdraw()
# r.pay_online_course(a_amount=2000)



# import random
# class Mbank:
#     def __init__(self, balance, nurs_amount, pin , phone):
#         self.balance = balance
#         self.nurs_amount = nurs_amount
#         self.pin = pin
#         self.phone = phone
#     def login(self):
        
#     def deposit(self):
#         if self.pin != a:
#             print("Ваш пин код не правилный")
#         else:
#             c = self.balance + self.nurs_amount
#             b = self.nurs_amount - self.nurs_amount
#             print("Ваш баланс:", c)
#             print("Баланс Ариета:", b)
#             print("Успешно")


#     def withdraw(self):
#         if self.pin != a:
#             print("Ваш пин код не правилный")
#         elif self.phone != 708962414:
#             print("Ваш номер телефон не правилный")
#         else:
#             g = self.nurs_amount - 500
#             f = self.nurs_amount - g
#             print("Баланс Ариета:", f)
#             print("Успешно")
# a = random.randint(1111, 9999)
# print(a)
# izabek = Mbank(balance=1000, nurs_amount=1000, pin=a, phone=708962414)
# izabek.deposit()
# izabek.withdraw()



# class Mbank:
#     def __init__(self, balance, nurs_amount, pin, login):
#         self.balance = balance
#         self.nurs_amount = nurs_amount
#         self.pin = pin
#         self.login = login


#     def login_mbank(self):
#         if self.pin != 0000:
#             print("Ваш пин код не правилный")
#             return False
#         elif self.login != "Ariet":
#             print("Ваш логин не правилный")
#             return False
#         else:
#             return True
        

#     def deposit(self):
#         a = self.balance + self.nurs_amount
#         b = self.nurs_amount - self.nurs_amount
#         print("Ваш баланс:", a)
#         print("Баланс Нурсултана:", b)


#     def withdraw(self):
#         g = self.nurs_amount + 5000
#         f = self.nurs_amount - g
#         print("Баланс Нурсултана:", f)
    

# def transfer():
#         c = Mbank(balance=1000, nurs_amount=1000, pin=0000, login="Ariet")
#         if c.login_mbank:
#             izabek = Mbank(balance=1000, nurs_amount=1000, pin=0000, login="Ariet")
#             izabek.deposit()
#         elif c.login_mbank:
#             izabek = Mbank(balance=1000, nurs_amount=1000, pin=0000, login="Ariet")
#             izabek.withdraw()
#         else:
#             print("что то пошло не так")

# transfer()