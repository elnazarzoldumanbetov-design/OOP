
 # class Product:
#     def __init__(self,name,price):
#         self.name = name 
#         self.price = price
# a = Product(name = "Apple",price = 100)
# with open("product.txt", "w") as f:
#     f.write(f"")
#     import json
# User = [
#     {"name" = a.name,
#      "price" = a.price
#      }
# ]


# import json
# class Mountains:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# a = Mountains(name = "Ariet",age = 13)
# with open("mountains.txt", "w") as f:
#     json.dump({
#         "name": a.name,
#         "age": a.age
#                 }, f, indent=2)


# import json
# class Python:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# b = Python(name = "Ariet",age = 13)
# c = Python(name = "Arsen",age = 12)
# a = [

#     {
#         "name": b.name,
#         "age": b.age
#     },
#     {
#         "name":c.name,
#         "age":c.age
#     }
# ]
# with open("python.txt", "w") as f:
#     json.dump(a,f,indent=4)


# import json
# class Python:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# b = Python(name = "Ariet",age = 13)
# c = Python(name = "Arsen",age = 12)
# d = Python(name = "Abidin",age = 11)
# r = Python(name = "Malik",age = 13) 
# a = [

#     {
#         "name": b.name,
#         "age": b.age
#     },
#     {
#         "name":c.name,
#         "age":c.age
#     },
#     {
#         "name":d.name,
#         "age":d.age
#     },
#     {
#         "name":r.name,
#         "age":r.age
#     }
# ]
# with open("friends.txt", "w") as f:
#     json.dump(a,f,indent=2)