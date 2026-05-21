#Контекстный менеджер
#Это работа с файлами, его можно открыть закрыть и читать
#Работа с контекстным менеджером является безопасным так как она даже в случьи ошибки закрывает за собой

#Для чего используется ?
# открыть → использовать → закрыть

# ❗️ Проблема без него
# Если работаете с важными файлами и забываете закрыть то может быть утечка данных

# w = write
# r = read
# a = перезаписать

# with open("test.txt", "w") as f:
#     print(f.write("Hello world"))


# with open("test.txt", "r") as f:
#     print(f.read())


# with open("test.txt", "a") as f:
#     print(f.write("\tИзабек\tПривет"))

# a = 10


# 🔹 Что такое \n

# 👉 \n — это символ переноса строки
# \n говорит Python: “перейди на новую строку”

# 📌 Простой пример
# print("Hello\nWorld")

# 👉 Вывод:

# Hello
# World

# 🔹 \t — табуляция (отступ)

# print("Hello\tWorld")

# 👉 вывод:
# Hello    World

# ⚠️ Не повторять этих ошибок или думать что так правильно!

# open() сам всё создаёт

# 👉 Нет:

# "r" ❌ не создаёт а только читает 
# "w" ✅ создаёт 
# "a" ✅ создаёт если нет или обновляет


#1
# with open("log.txt", "w") as f:
#     print(f.write("Hello\nWorld"))

#2
# with open("log.txt", "w") as f:
#     print(f.write("Python\nJava\nC++"))
# #3
# with open("test.txt", "w") as f:
#     f.write("Ariet\n2012\n7a")
# #4
# name = "Ariet"
# age = 13
# print(f"Name: {name}\nAge: {age}")

