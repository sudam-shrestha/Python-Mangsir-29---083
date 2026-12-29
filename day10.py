# import calc as c
# print(calc.add(1, 2, 3, 56, 76, 23))
# print(calc.mul(1, 2, 3, 56, 76, 23))


# from calc import add,sub
# print(add(12,4))
# print(sub(12,4))

# from calc import *
# print(add(12,4))
# print(sub(12,4))


# from calc import add as addition ,sub
# print(addition(12,4))
# print(sub(12,4))


# def add():
#     pass

# add()


# import demo.hello as d

# print(d.add(12, 4, 5))


# import random
# random.randint()

# from random import randint, randrange

# import math

# from math import sqrt


# HOF

# def hfunc(func):
#     return func


# def apply_operator(func, n):
#     return func(n) # square(7)


# def double(n):
#     return n*2

# def square(n):
#     return n**2

# # square(5)

# print(apply_operator(double, 7))
# print(apply_operator(square, 7))


# login = False

# def show_data(func):
#     if login:
#         return func
#     else:
#         return "user not loggedin"

# def dashboard():
#     return "dashboard"

# def profile():
#     return "profile"

# def certificate():
#     return "certificate"

# # print(profile())
# print(show_data(profile))
# print(show_data(dashboard))


# Map

# nums = [1, 2, 3, 4, 5]
# sq = [1, 4, 9, 16, 25]

# names = ["Ram", "Shyam", "Hari"]
# len_names = [3, 5, 4]

# nums = [1, 2, 3, 4, 5]
# sq = []
# for n in nums:
#     sq.append(n*n)
# print(sq)


# names = ["Ram", "Shyam", "Hari"]
# len_names = []
# for n in names:
#     len_names.append(len(n))
# print(len_names)

# using map
# nums = [1, 2, 3, 4, 5]

# def sq(n):
#     return n * n

# sq_nums = list(map(sq, nums))
# print(sq_nums)

# names = ["Ram", "Shyam", "Hari"]

# def len_str(n):
#     return len(n)

# len_names = list(map(len_str, names))
# print(len_names)


# Lambda Function-one line function, use & throw func, nameless function
# lambda n: len(n)
# lambda : "hello"

# names = ["Ram", "Shyam", "Hari"]
# len_names = list(map(lambda n: len(n), names))
# print(len_names)


# nums = [1, 2, 3, 4, 5]
# d_nums = list(map(lambda num: num * 2, nums))
# print(d_nums)