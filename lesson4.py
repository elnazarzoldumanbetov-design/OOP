# Новая тема - модули(библиотека)
# модуль это коробка с готовым кодом
# легкая тема

# 1.math

# import math
# print(math.sin(16))

# import random
# print(random.randint(1,1))

# import datetime
# print(datetime.datetime.now())

# from lesson3 import add
# add(5,3)





# 🟢 1. math — корень числа + защита

# 👉 Задание:
# Пользователь вводит число → вывести квадратный корень

# 📌 Использовать:


# def matematic
# math.sqrt
# try/except ValueError

#1
# import math
# def matematic(a):
#     try:
#         with open("log.txt","w") as f:
#             f.write(f"{math.sqrt(a)}")
#     except ValueError:
#         print("Ошибка")
# matematic(16)


# 🟡 3. random — угадай число

# 👉 Задание:

# компьютер генерирует число (1–5)
# пользователь вводит число
# сравнить

# 📌 Использовать:

# random.randint
# try/except

#3
# import random
# def r(a):
#     try:
#         with open("log.txt", "w") as f:
#             r = random.randint(1,100)
#             print(r)
#             if r == a:
#                 f.write("успешно")
#             else:
#                 f.write("не успешно ")
#     except ValueError:
#         print("Ошибка")
# r(67)


#4
# import random
# def game():
#     try:
#         with open("log.txt","w") as r:
#             a = int(input("Введите число: "))
#             print(f"{a}")
#             b = random.randint(1,100)
#             print(f"{b}")
#             if a == b:
#                 r.write("succes")
#                 print(f"{a}")
#             else:
#                 r.write("not succes")
#                 print(f"{b}")
#     except ValueError:
#         print("Ошибка")
# game()



# 🟢 2. math — степень

# 👉 Условие:
# Функция:

# def power(a, b):

# 📌 Вывести a ** b

# import math
# def power(a, b):
#     try:
#         with open("log.txt", "w") as f:
#             f.write(f"{a ** b}")
#     except FileNotFoundError:
#         print("файл табылган жок!")
# power(10, 10)

#5
# 🟡 5. datetime — текущее время в лог

# 👉 Задание:

# вывести время
# записать в файл

# 📌 Использовать:

# datetime.datetime.now()
# with open

# import datetime
# def r():
#     try:
#         with open("log.txt","w") as f:
#             a = datetime.datetime.now()
#             f.write(f"{a}")
#     except FileNotFoundError:
#         print("файл табылган жок!")
# r()

#7
# 🟡 6. логирование с функцией
# def log_message(text):

# 👉 Записать:

# [time] text

# 📌 Использовать:

# datetime
# with

# import datetime
# def log_message(text):
#     try:
#         with open("log.txt","w") as f:
#             a = datetime.datetime.now()
#             f.write(f"[time:]\n{text} {a}")
#     except FileNotFoundError:
#         print("файл табылган жок!")
# log_message("time:")

# 🟠 7. обработка ввода + файл

# 👉 Пользователь вводит число
# 👉 записать в файл

# 📌 Если ошибка:

# вывести сообщение (try/except)
# 🟠 8. функция + math + лог
# def calc_sqrt(n):

# 👉 Логика:

# посчитать корень
# записать в файл

# 📌 Обработать:

# отрицательные числа

#7
# import math
# try:
#     with open("log.txt", "w") as f:
#         a = input("Введите число: ")
#         f.write(f"{a}")
# except Exception:
#     print("Ошибка")

#8
# import math
# def calc_sqrt(n):
#     try:
#         with open("log.txt", "w") as f:
#             a = math.sqrt(n)
#             f.write(f"{a}")
#     except Exception:
#         print("Ошибка")
# calc_sqrt(16)
#########
# 🟠 9. random + try + функция + файл
# def guess_game():

# 👉 Логика:

# random число
# input
# сравнение
# запись результата в файл



# 🔴 10. мини-проект 

# 👉 “Система логов”

# Функции:

# ввод данных
# обработка ошибок
# запись в файл
# добавление времени

# 📌 Использовать:

# math
# random
# datetime
# try/except
# with
# def

#9
# import math,random
# def guess_game():
#     try:
#         with open("log.txt", "w") as f:
#             a = random.randint(1,10)
#             b = int(input("Введите число: "))
#             if a == b:
#                 f.write(f"{a} = {b}")
#             else:
#                 f.write(f"{a} != {b}")
#     except ValueError:
#         print("Ошибка")
# guess_game()

#10
# import math,random,datetime
# def r():
#     try:
#         with open("log.txt", "w") as f:
#             a = random.randint(1,10)
#             b = datetime.datetime.now()
#             d = math.sqrt(a)
#             f.write(f"{a}\n{d}\n{b}")
#     except ValueError:
#         print("ошибка")
# r()