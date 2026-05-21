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
#             a = (int(len(r)))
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



#6
# def check_type(value):
#     try:
#         with open("log.txt", "w") as f:
#             print(isinstance(value, int))
#             print(isinstance(value, str))
#             f.write(value)
#     except Exception:
#         check_type(17)

#7
# try:
#     with open("log.txt" , "w") as f:
#         a = "apple, banana, orange"
#         print(f.write(f"{a.split()}\n"))
#         print(f.write(f"{a.strip(",")}"))
# except FileNotFoundError:
#     print("файл табылган жок!")

#8
# def a():
#     try:
#         with open("log.txt" , "w") as f:
#             a = ["abc", 123, "def", 456]
#             for i in a:
#                 r = []
#                 if isinstance(i, int):
#                     r.append(int(i))
#                     f.write(f"{r}")
#     except FileNotFoundError:
#         print("файл табылган жок ")
# a()

#9
# def process(text):
#     try:
#         with open("test.txt", "w") as f:
#             a = text.lower()
#             f.write(f"{a.split()}")
#     except Exception as e:
#         print("Ошибка", e)
#         process("    HELLO WORLD    ")

#10
