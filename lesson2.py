# Новая тема 
# исключенние - try/except
# используется для того чтобы заранее определить ошибку и увидомлить ползователей об ошибке

# try:
#     a = int(input("Введите номер телефона: "))
# except ValueError:
#     print("Вы ввели не число удетитесь о корректности ваших данных")

# try:
#     a = int(input("Введите номер телефона: "))
# except ValueError:
#     print("Вы ввели не число удетитесь о корректности ваших данных")
    



# def longest_value(**kwargs):
#     try:
#         with open("test.txt", "a") as f:
#             longest = 0
#             long = None 
#             for key, value in kwargs.items():
#                 if len(value) > longest:
#                     long = key
#             f.write(f"{key} - {value}")
#     except FileNotFoundError:
#         print("ошибка работы с файлом")




# longest_value(name="Ali", city="Bishkek", job="Developer",)


# Задача
# Использовать 
# Исключение
# Контекстный менеджер
# написать два input и их плюсовать
# Выводить ошибку на Except если ValueError

# try:
    # with open("logs.txt", "a") as f:
    #     a = input("Введите 1-число:")
    #     b = input("Введите 2-число:")
#         f.write()
# except ValueError:
#     print("вы не ввели число")

# try:
#     with open("logs.txt", "a") as f:
#         a = int(input("Введите 1-число:"))
#         f.write(f"{a}")
# except ValueError:
#     print("Вы ввели не число!")

# try:
#     with open("logs.txt", "a") as f:
#         a = int(input("Введите 1-число:"))
#         b = int(input("Введите 2-число:"))
#         c = a / b
        # print(c)
#         f.write(f"{a} / {b} = {c}")
# except ZeroDivisionError:
#     print("разделение на 0 не возможно")

# try:
#     f = open("test.txt", "r")
#     print(f.read())
# except FileNotFoundError:
#     print("ошибка файл не найден")


# a = {"name":"Ariet"}
# print(a["age"])

# a = 30
# a.upperr()


#1
# ❌ SyntaxError
# print("python
      
#2
# ❌ IndentationError
# if False:
# print("True")

#3
# ❌ NameError
# name = "Ariet"
# print(age)

#4
# ❌ 4. TypeError
# a = 12
# b = "age"
# print(a + b)

#5
# ❌ 5. ValueError
# a = int(input("Введите число: "))
# print(a)

#6
#❌ 6. FileNotFoundError
# open("tekst.txt", "r")

#7
#❌ 7. ZeroDivisionError
# 100 / 0

#8
# ❌ 8. KeyError
# age = {"age": 13}
# print(age["name"])

#9
# ❌ 9. IndexError
# a = [1, 2, 3]
# print(a[5])

#10
# ❌ 10. AttributeError
# a = 30
# a.upperr()


# 🟢 1. Убрать пробелы

# 👉 Условие:
# Пользователь вводит строку с пробелами:

# "   hello   "

# 👉 Вывести:

# hello

# with open("log.txt" , "w") as f:
#     a = "   Hello    "
#     print(f.write(a.strip()))

# 🟢 2. Сделать всё маленькими буквами
# Input: HELLO
# Output: hello

#2
# with open("log.txt" , "w") as f:
#     a = "HELLO"
#     print(f.write(a.lower()))



# 🟡 3. Разделить строку
# Input: apple banana orange

# 👉 Вывести список:

# ['apple', 'banana', 'orange']
#3
# try:
#     with open("log.txt" , "w") as f:
#         a = "apple, banana, orange"
#         print(f.write(f"{a.split()}"))
# except FileNotFoundError:
#     print("файл табылган жок!")

# 🟡 4. Посчитать слова
# 👉 Условие:
# Пользователь вводит строку
# 👉 Вывести:
# сколько слов в строке
# 📌 Подсказка: .split()


# try:
#     with open("log.txt", "w") as f:
#         a = (input("Введите слова: "))
#         s = a.split()
#         f.write(str(len(s)))
# except FileNotFoundError:
#     print("Файл табылган жок")



#5 
# try:
#         with open("log.txt", "a") as f:
#             r = input("Введите число: ")
#             a = len(r)
#             if a < 5:
#                 f.write(int(a))
#             else:
#                 print("ошибка")
# except FileNotFoundError:
#     print("файл табылган жок!")


# 🟠 6. Проверка типа (функция)
# def check_type(value):

# 👉 Если:

# число → "Это число"
# строка → "Это строка"
# print(isinstance(a, int))
# print(isinstance(b, str))
# print(isinstance(c, dict))


# 📌 Использовать: isinstance()

# 🟠 7. Очистка строки + разделение

# 👉 Условие:

# Input: "   apple, banana, orange   "

# 👉 Нужно:

# убрать пробелы
# разделить по запятой

# 👉 Вывод:

# ['apple', 'banana', 'orange']

# 📌 Использовать:

# .strip()
# .split(",")
# 🟠 8. Найти числа в строке
# Input: "abc 123 def 456"

# 👉 Вывести:

# [123, 456]

# 📌 Подсказка:

# .split()
# isdigit()
# 🔴 9. Функция обработки строки
# def process(text):

# 👉 Должна:

# убрать пробелы
# сделать lower
# вернуть список слов
# Input: "  HELLO WORLD  "
# Output: ['hello', 'world']

# 🔴 10. Работа с файлом 

# 👉 Условие:

# В файле:

# Hello
# WORLD
# Python

# 👉 Нужно:

# прочитать файл
# все строки привести к lower
# вывести
# hello
# world
# python


# ушуларды жаза берсен болот бутсон
#6
def check_type(value):
    print(isinstance(value, int))
    print(isinstance(value, str))
check_type("age")
check_type(13)