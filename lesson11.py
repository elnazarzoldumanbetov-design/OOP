# Задача 6:
# Тема: Такси система 🚕
# Абстрактный класс:
# Ride
# Методы:
# calculate_price(distance)
# start_ride()
# Реализации:
# EconomyRide
# ComfortRide
# BusinessRide
# Логика:
# цена разная:
# economy → 5 сом / km
# comfort → 10 сом / km
# business → 20 сом / km
# Задача:
# создать список поездок
# вызвать расчет цены
# вызвать старт поездки


# from abc import ABC, abstractmethod
# class Ride(ABC):
#     @abstractmethod
#     def calculate_price(self, distance):
#         pass
# class EconomuRide(Ride):
#     def calculate_price(self, distance):
#         print(f"economy → 5 сом / km, km =  {distance} , итоге= {5 * distance}")


# class ComfortRide(Ride):
#     def calculate_price(self, distance):
#         print(f"comfort → 10 сом / km, km =  {distance} , итоге= {10 * distance}")


# class BusinessRide(Ride):
#     def calculate_price(self, distance):
#         print(f"business → 20 сом / km, km =  {distance} , итоге= {20 * distance}")
 
# Ride = [EconomuRide(), ComfortRide(), BusinessRide()]

# for ride in Ride:
#     ride.calculate_price(4)



# Задача 5 (интерфейс + логика)
# Тема: Уведомления

# Абстрактный класс:

# Notifier
# Метод:
# send(message)
# Реализации:
# EmailNotifier
# SMSNotifier
# TelegramNotifier
# Условие:

# Отправить одно сообщение через все каналы.


from abc import ABC, abstractmethod
class Notifier(ABC):
    @abstractmethod
    def send(self, message):
        pass

 
class EmailNotifiler(Notifier):
    def send(self, message):
        print(f"собщение из EmailNotifiler:{message}")


class SMSNotifiler(Notifier):
    def send(self, message):
        print(f"собщение из SMSNotifiler:  {message}")


class TelegramNotifiler(Notifier):
    def send(self, message):
        print(f"собщение из TelegramNotifiler:  {message}")
 
Notifier = [EmailNotifiler(), SMSNotifiler(), TelegramNotifiler()]

for notifier in Notifier:
    notifier.send("Hello")
    elnazarzoldumanbetov@gmail.com