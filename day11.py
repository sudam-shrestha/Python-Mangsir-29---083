# Filter

# names = ["Ram", "Shyam", "hari", "Rita", "ramesh", "Sita"]

# c_names = list(map(lambda n: n.capitalize(), names))

# r_names = list(filter(lambda name: name[0] == "R", c_names))
# print(r_names)


# Sorted->order

# names = ["Ram", "Shyam", "Hari", "Rita", "Ramesh", "Sita"]
# names.sort()
# print(names)

# s_names = sorted(names)
# print(names)
# print(s_names)


# names = ["Ram", "Shyam", "Hari", "Rita", "Ramesh", "Sita", "Banananana"]

# s_names = sorted(names, key=lambda n : len(n), reverse=True)
# print(s_names)
# [78,50,89,60]
# students = [("Ram", 78), ("Shyam", 50), ("Hari", 89), ("Rita", 60)]
# s_students = sorted(students, key=lambda s: s[1], reverse=True)
# print(s_students)


# Recursion

# def countdown(n):
#     if n == 0:
#         return
#     countdown(n-1)
#     print(n)


# countdown(5)
# def countdown(5):
#     if 5 == 0:
#         return
#     print(5)
#     def countdown(4):
#         if 4 == 0:
#             return
#         print(4)
#         def countdown(3):
#             if 3 == 0:
#                 return
#             print(3)
#             def countdown(2):
#                 if 2 == 0:
#                     return
#                 print(2)
#                 def countdown(1):
#                     if 1 == 0:
#                         return
#                     print(1)
#                     def countdown(0):
#                         if 0 == 0:
#                             return
#                         print(0)
#                         countdown(0-1)
#                      print(1)
#                    print(2)
#                 print(3)
#               print(4)
#             print(5)
# countdown(5)


# 5! -> 5x4x3x2x1
# 5! -> 5x4!
# 4! -> 4x3!
# 3! -> 3x2!
# 2! -> 2x1!
# 1! -> 1
# n! = n x (n-1)!


# def factorial(3):
#     if 3 <= 1:
#         return 1
#     return 3 * def factorial(2):
# if 2 <= 1:
#     return 1
# return 2 * def factorial(1):
#                 if 1 <= 1:
#                     return 1
#                 return 1 * factorial(1-1)


# def factorial(3):
#     if 3 <= 1:
#         return 1
#     return 3 * 2*1


# print(factorial(3))

# def factorial(n):
#     if n <= 1:
#         return 1
#     return n * factorial(n-1)


# print(factorial(5))


# def sum_digits(n):
#     # result -> 1+2+3=>6
#     if n <10:
#         return n
#     return n%10 + sum_digits(n//10)

# # 120
# # 3+2

# # 123456789

# # 12%10
# # 12//10->1

# # 123//10-> 12
# print(sum_digits(423))


# 0,1,1,2,3,5,8,13,.....
# fib-> fib(n-1)+fib(n-2)


def fib(n):
    if n < 1:
        return
    if n == 1:
        return 0
    if n == 2:
        return 1

    return fib(n - 1) + fib(n - 2)


# print(fib(-2))

# for i in range(1, 11):
#     print(fib(i))

# nums = list(range(1,10,2))
# print(nums)