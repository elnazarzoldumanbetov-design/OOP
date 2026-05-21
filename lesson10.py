# Полиморфизм в Python — это когда один и тот же метод или действие работает по-разному для разных объектов.
# Полиморфизм — это способность разных объектов
# иметь одинаковые методы,
# но выполнять их по-разному.


# print(len("hello"))  
# print(len([1, 2, 3]))



# class Dog:
#     def sound(self):
#         print("Гав")

# class Cat:
#     def sound(self):
#         print("Мяу")


# dog = Dog()
# cat = Cat()

# dog.sound()
# cat.sound()



#Абстракция это когда дочерние классы обьязаны использовать абрактный метод Отцовского класса

# from abc import ABC, abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass


#     def eat(self):
#         pass


# class Dog(Animal):
#     def sound(self):
#         print("Гав")

#     def eat(self):
#         print("Эт")


# class Cat(Animal):
#     def sound(self):
#         print("Мяу")

#     def eat(self):
#         print("Корм")


# animals = [Dog(), Cat()]


# for animal in animals:
#     animal.sound()
#     animal.eat()


# class Payler:
#     def pay(self):
#         print("Оплата через Payler")

# class OBank:
#     def pay(self):
#         print("Оплата через OBank")

# class MBank:
#     def pay(self):
#         print("Оплата через MBank")


# payments = [Payler(), OBank(), MBank()]

# for payment in payments:
#     payment.pay()

# Задача 1 (наследование + полиморфизм)

# Создай абстрактный класс:

# Transport
# Абстрактный метод:
# move()
# Реализации:
# Car → "Едет по дороге"
# Plane → "Летит в небе"
# Boat → "Плывет по воде"
# Задача:

# Создать список транспорта и вызвать move() в цикле.



# from abc import ABC, abstractmethod
# class Transport:
        
#         @abstractmethod
#         def move(self):
#             pass


# class Car(Transport):
#     def move(self):
#         print("Едет по дороге ")


# class Plane(Transport):
#     def move(self):
#         print("Летит в небе")


# class Boat(Transport):
#      def move(self):
#         print("Плывет по воде")


# Transport = [Car(), Plane(), Boat()]

# for Transport in Transport:
#     Transport.move()


# Задача 2
# Абстрактный класс:

# Payment
# Метод:
# pay(amount)
# Реализации:
# CardPayment → "Оплата картой: 1000"
# CashPayment → "Оплата наличными: 1000"
# CryptoPayment → "Оплата криптой: 1000"
# Условие:

# Передай сумму 1000 и вызови метод у всех.


# from abc import ABC, abstractmethod
# class Payment(ABC):
#     @abstractmethod
#     def pay(self):
#         pass
    
# class CardPayment(Payment):
#     def pay(self, amount):
#         print("Оплата картой")

# class CashPayment(Payment):
#     def pay(self, amount):
#         print("Оплата наличными")

# class CryptoPayment:
#     def pay(self, amount):
#         print("Оплата криптой")


# payment = [CardPayment(), CashPayment(), CryptoPayment()]

# for payments in payment:
#     payments.pay(1000)




# Задача 3
# Тема: Доставка заказов

# Абстрактный класс:

# Delivery
# Метод:
# deliver(order_id)
# Реализации:
# BikeCourier → "Доставка на велосипеде заказа #123"
# CarCourier → "Доставка на машине заказа #123"
# DroneCourier → "Доставка дроном заказа #123"
# Дополнительно:

# Список курьеров → цикл → доставка


# from abc import ABC, abstractmethod
# class Delivery(ABC):
#     @abstractmethod
#     def deliver(self):
#         pass

# class BikeCourier(Delivery):
#     def deliver(self, order_id):
#         print(f"Доставка на велосипеде заказа {order_id}")

# class CarCourier(Delivery):
#     def deliver(self, order_id):
#         print(f"Доставка на машине заказа {order_id}")


# class DroneCourier(Delivery):
#     def deliver(self, order_id):
#         print(f"Доставка дроном заказа {order_id}")

# Delivery = [BikeCourier(), CarCourier(), DroneCourier()]

# for deliverr in Delivery:
#     deliverr.deliver(123)




