# Data Structure- list, tuple, set, dictionary

# List-> collection of data [1,2,"Ram",1, True, 4.5, ["KTM", "Pokhara","Dharan"]]
# 1. maintains order
# 2. heterogenus
# 3. mutable

# names = list("sudam","hari")

# courses = ["Python", "Django", "Laravel", "Data Science", "ML"]
# ccourses = courses.copy()
#             0         1          2           3            4
#            -5        -4         -3          -2           -1
# print(courses[-1])
# length = len(courses)
# middle = length//2
# print(courses[middle])

# print(courses[len(courses)//2])


# Slicing
# slice_courses = courses[1:]
# print(slice_courses)

# print(courses)
# courses.append("MERN")
# courses.insert(2,"Photoshop")
# more_courses = ["Course1", "COurse2", "Course3"]
# courses.extend(more_courses)
# courses.remove("Django")
# courses.pop(0)
# # courses.sort(reverse=True)
# print(courses)
# courses.reverse()
# print(courses)
# courses.clear()
# print(courses)

# courses2 = [
#     ["Python", 1499],
#     ["Django", 2499],
#     ["Laravel", 2499],
#     ["Data Science", 1999],
#     ["ML", 1999],
# ]


# Tuple->same as list except it is immutable, ()
# courses = ("Python", "Django", "Laravel", "Data Science", "ML")
# print(courses[3])


# Looping Statement-> for loop, while loop

# name = "Sudam"
# for n in name:
#     print(n)


# courses = ["Python", "Django", "Laravel", "Data Science", "ML"]

# for course in courses:
#     print(course)
#     print("**********")


# name, email, phone = ("Sudam", "sudam@gmail.com", "987654345")  # Unpacking
# name = student[0]
# email = student[1]
# phone = student[2]
# name, email, phone = student

# print(name)
# print(email)
# print(phone)


# year, month, day = (2026, 12, 18)
# date = (2026, 12, 18)
# date_list = list(date)


# List Assignment
# 1. Create a list of 5 student marks. Print the highest, lowest, sum and average (use max ,
# min , sum , len )

# s1 = float(input("Enter s1 marks: "))
# marks = [68, 90, 87, 60, 56]
# highest = max(marks)
# print(highest)
# lowest = min(marks)
# print(lowest)
# total = sum(marks)
# print(total)
# average = round(total/len(marks), 2)
# print(average)


# 2. Take a list [4, 7, 1, 9, 7, 3, 7] . Print how many times 7 appears, remove all 7 s,
# then print the sorted list in descending order.

# nums = [4, 7, 1, 9, 7, 3, 7]
# # print(nums.count(7))
# # nums.remove(7)
# # print(nums)
# for n in nums:
#     if n == 7:
#         nums.remove(7)
# nums.sort(reverse=True)
# print(nums)

# 4. Write a program that takes a list of words and prints only those with length greater
# than 4, converted to uppercase.

# words = ["apple", "banana", "ram", "hello", 'hi']
# new_words = []

# for w in words:
#     if len(w)>4:
#         new_words.append(w.upper())
# print(new_words)

