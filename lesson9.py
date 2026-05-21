# Инкапсуляция в ООП 
# 📌 Что такое инкапсуляция

# Инкапсуляция — это принцип ООП, при котором:

# данные внутри объекта скрываются, и доступ к ним происходит только через специальные методы.




# Программалоодо инкапсуляция – бул принциб, ага ылайык субъекттердин ички түзүмү атайын
# “кабкага” бириктирилип, сырттан кийлигишүүдөн жашырылышы керек.


# Основные уровни доступа в Python

# 1. Открытый (public)
# self.name
# доступен всем

# 2. Защищённый (protected)
# self._name

# 3. Приватный (private)
# self.__name

# скрыт внутри класса


# Итог урока

# ✔ Инкапсуляция = скрытие данных + контроль доступа
# ✔ Используем __ для защиты
# ✔ Работаем через методы
# ✔ Это защита от неправильного использования

# class User:
#     def __init__(self, name, age):
#         self.name = name
#         self.__age = age
#     def get_age(self):
#         return self.__age
#     def set_age(self, age):
#         if age > 0:
#             self.__age = age
#         else:
#             print("Возраст не можеть быть отрицателным")


# Сделать класс BankAccount:

# Требования:
# баланс хранится скрыто
# есть метод deposit(amount)
# есть метод withdraw(amount)
# нельзя уйти в минус
# есть метод get_balance()

# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance
    

#     def deposit(self, amount):
#          self.amount = amount

    
#     def withdraw(self, amount):

#         if  amount >  0 :
#                 self.amount = self.amount
#         else:
#             print("нельзя уйти в минус")

#     withdraw(amount=100)
#     deposit()


# class BankAccount:
#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.__balance = balance 

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount

#     def withdraw(self, amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("Ошибка: Недостаточно средств или неверная сумма!")

#     def get_balance(self):
#         return self.__balance

# acc = BankAccount("Иван", 1000)
  
# acc.__balance = -5000000  

# print(acc.get_balance())


