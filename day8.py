# Assignment 3 — Dictionary Iteration
# • Create a dictionary: scores {"Ram": 85,
# "Sita"
# 95, "Shyam": 88}
# : 92,
# "Hari" :
# 78,
# " Not
# "Gita":
# through the dictionary and print: Name — Score
# • Find and print the student with the highest score (without using max() ).
# • Calculate and print the average score
# • Print names Of students who scored above 85


# scores = {"Ram": 85, "Sita": 92, "Hari": 78, "Gita": 95, "Shyam": 88}

# highest_score = 0
# highest_name = None

# # [("Ram",85),("Sita",92),....]
# # name,score= ("Ram",85)

# for name,score in scores.items():
#     if score>highest_score:
#         highest_score = score
#         highest_name = name

# print(f"Highest score is {highest_score} scored by {highest_name}.")


# user_input = "apple banana apple mango banana apple" # ["apple","banana","apple",....]
# # {
# #     "apple":3,
# #     "banana":2
# # }

# words = user_input.split(" ")
# # print(words)
# # print(words.count("apple"))

# word_frequency ={}

# for w in words:
#     word_frequency[w] = words.count(w)

# print(word_frequency)


# Function
# a = int(input("Enter a num: "))
# b = int(input("Enter another num: "))
# print(a+b)

# c = int(input("Enter a num: "))
# d = int(input("Enter another num: "))
# print(c+d)

# def greet(name, course="Python"):
#     print(f"Hello {name}")
#     print(f"Welcome to {course} class")

# greet("Ram")
# greet(name="Shyam", course="Laravel")
# greet("Sita", course="Django")


# def add(a, b, c=0, d=0, e=0):
#     print(a + b + c + d + e)

# add(34, 6, 78, 90)
# add(34, 78)
# add(34, 78, 90, 1, 45)

# def add(*nums): # *args
#     # print(nums)
#     total = 0
#     for n in nums:
#         total+=n
#     print(f"Total Sum: {total}")

# add(1,6)


# def add(a,b,*nums): # *args
#     # print(nums)
#     total = 0
#     for n in nums:
#         total+=n
#     print(f"Total Sum: {total}")

# add(1,6, 7,8)


# def profile(name,age, **kwargs): # *kwargs
#     print("*********************")
#     print(f"Name: {name}")
#     print(f"Age: {age}")
#     # print(f"Grade: {grade}")
#     for k,v in kwargs.items():
#         print(f"{k.capitalize()}: {v}")
#     print("*********************\n")


# profile(name="Ram", age=12, grade=10, gpa=3.6)
# profile(name="Shyam", age=27, salary="Rs.10000/-", occupation="Worker")


# combined func format def function_name(reg_positional_arg, *args, reg_kwargs, **kwargs):


# print("hello","hi","yoo", end=",,,,,")


def demo(hello):
    print(hello)


demo({"name": "sudam", "roll": 1})
