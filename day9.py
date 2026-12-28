# function

# name = input("Enter your name: ")

# def add(a,b):
#     result = a+b
#     # print(result)
#     return result

# print(add(5,6)) #"hi"

# total = add(4,5)
# # print(total*2)
# print(total)


# local & global variable

# count = 0 #global variable

# def demo():
#     global count
#     count+=1
#     print(count)

# demo()
# demo()
# demo()

# count = 1
# def demo():
#     count = 0 #local variable
#     count+=1
#     print(count)

# demo()

# print(count)


# Assignment 1

# def sq(n):
#     return n**2

# print(sq(3))
# print(sq(2))
# print(sq(4))
# print(sq(5))


# def is_even(n):
#     if n %2 ==0:
#         return True
#     else:
#         return False

# print(is_even(4))
# print(is_even(7))


# Assignment 2

# def power(base, exponent=2):
#     return base**exponent

# print(power(4, 3))


# Assignment 3

# def book_ticket(flight, passenger, date, seat="Economy"):
#     print(f"""*********************
# Flight: {flight}
# Passenger: {passenger}
# Date: {date}
# Seat: {seat}
# *********************\n""")


# book_ticket("Buddha Airlines", "Ram", "2026-12-30", "Business Class")
# book_ticket(
#     passenger="Ram", date="2026-12-30", seat="Business Class", flight="Buddha Airlines"
# )

# book_ticket("Buddha Airlines", "Ram", date="2026-12-30", seat="Business Class")


# Assignment 4

# def longest_word(*words):
#     lw = None
#     ll = 0
#     for w in words:
#         if len(w) > ll:
#             ll = len(w)
#             lw = w

#     return lw


# result = longest_word("hello", "hi", "apple", "banana", "mango")
# print(result)


# Assignment 5


# def build_profile(**kwargs):
#     print("*****************")
#     for k,v in kwargs.items():
#         print(f"{k.capitalize()}: {v}")
#     print("*****************\n")


# build_profile(name="Ram Bahadur", address="KTM", grade="10", rollno="7")
# build_profile(name="Shyam", address="Dharan", occupation="Teacher", salary="Rs.25,000/-")


# Assignment 7


# def statistics(*nums):
#     total = sum(nums)
#     average = total/len(nums)
#     minimum = min(nums)
#     maximun = max(nums)

#     return total, average, minimum, maximun


# total, average, minimum, maximun = statistics(23, 4, 5, 678, 9)
# print(total)
# print(average)
# print(minimum)


# Assignment 8

# def divide(a, b):
#     if b == 0:
#         return "2nd value cannot be 0"

#     return a/b


# print(divide(12, 0))
# print(divide(12, 4))


students = {
    "Alice": {"name": "Alice", "age": 16, "city": "New York", "grade": "A"},
    "Bob": {"name": "Bob", "age": 17, "city": "Chicago", "grade": "B"},
    "Charlie": {"name": "Charlie", "age": 15, "city": "Los Angeles", "grade": "A+"},
    "Diana": {"name": "Diana", "age": 16, "city": "Houston", "grade": "A"},
    "Edward": {"name": "Edward", "age": 17, "city": "Phoenix", "grade": "B+"},
    "Fiona": {"name": "Fiona", "age": 15, "city": "Seattle", "grade": "A"},
    "George": {"name": "George", "age": 16, "city": "Denver", "grade": "B"},
    "Hannah": {"name": "Hannah", "age": 17, "city": "Boston", "grade": "A+"},
    "Ivan": {"name": "Ivan", "age": 15, "city": "Miami", "grade": "C+"},
    "Julia": {"name": "Julia", "age": 16, "city": "Austin", "grade": "A"},
    "Kevin": {"name": "Kevin", "age": 16, "city": "New York", "grade": "B+"},
    "Laura": {"name": "Laura", "age": 15, "city": "Chicago", "grade": "A"},
    "Mike": {"name": "Mike", "age": 16, "city": "Seattle", "grade": "B"},
    "Nina": {"name": "Nina", "age": 17, "city": "Los Angeles", "grade": "A+"},
    "Oscar": {"name": "Oscar", "age": 15, "city": "Houston", "grade": "B"},
}


# def filter_students(**kwargs):
#     """
#     Filter the students dictionary by any combination of fields.

#     Accepts any number of keyword arguments (e.g., age=16, city="New York",
#     grade="A"). A student is included in the result only if ALL provided
#     fields match (AND logic).

#     How it works:
#       1. **kwargs collects all passed filters into a dictionary.
#       2. For each student, it checks every filter key against the student's
#          corresponding field using student.get(k).
#       3. If ANY field doesn't match, the student is skipped (short-circuit
#          via `break`).
#       4. If ALL fields match, the student dict is appended to the result.
#       5. The matching list is printed.

#     Example:
#         filter_students(age=16, grade="A")
#         → returns students who are 16 AND have grade "A"
#         jjjjjjjjj
#         jjjjjjjjjjj
#         jjjjjjjjjjjjjjjjjjjjjjjj
#     """

#     result = []
#     for name, student in students.items():
#         matched = True
#         for k,v in kwargs.items():
#             if student.get(k) != v:
#                 matched = False
#                 break

#         if matched:
#             result.append(student)

#     print(result)


# filter_students(age=16, grade="A")


# print(filter_students.__doc__)
# help(filter_students)

# print(print.__doc__)

import calc


calc.add(23, 56, 7)
