# # Dict methods

# student = {
#     "name": "Ram",
#     "grade": 8,
#     "age": 14,
#     "gpa": 3.5,
#     "mother_number": 987654345,
#     "father_number": 976543456,
#     "address": {"city": "Dharan", "ward": 11}
# }

# # print(student.get("age", "No data"))
# # print(student.keys())
# # print(student.values())
# # print(student.items())
# student_list = student.items()

# # for data in student_list:
# #     print(f"{data[0]}: {data[1]}")
# # k,v =  data
# for k,v in student_list:
#     print(f"{k}: {v}")


# course = {"name": "Laravel", "price": 1499, "duration": "1.5months"}

# # for k,v in course.items():
# #     print(f"{k}:{v}")

# print(f"Name: {course["name"]}")
# print(f"Price: Rs.{course["price"]}")
# print(f"Duration: {course["duration"]}")


# course = {"name": "Laravel", "price": 1499, "duration": "1.5months"}

# print(course["name"])
# course["cost_price"] = 16500
# course["price"] = 1500
# print(course)

# nums = [1,2,3,4,5]
# num2 = [7,8,9,10]
# nums.extend(num2)
# print(nums)

# new_data = {"cost_price": 16500, "discount_percent": 80, "name":"Laravel PHP"}
# course.update(new_data)
# print(course)

# remove_item = course.pop("price")
# print(f"Removed Item: {remove_item}")

# remove_item = course.popitem()
# print(f"Removed Item: {remove_item}")
# print(course)


# player = {}

# player["ram"] = 4
# player["shyam"] = 6

# print(player)


# While Loop

# a = 1
# while a<10:
#     print("hello") 
#     print("hi")
#     a+=1


# a = 1
# while True:
#     print("hello", a) 
#     print("hi")
#     a+=1
#     if a>10:
#         break


# password = "1234"
# while True:
#     user_input = input("Enter your password: ")
#     if user_input == password:
#         break
#     print("Incorrect Password!")


# while True:
#     user_inpur = input("Enter 'quit' to exit: ")
#     if user_inpur == 'quit':
#         break
#     print(f"you entered: {user_inpur}")


# if True:
#     pass


# while True:
#     pass

# print("hello")

# num = 0
# while num<10:
#     num+=1
#     if num%2==0:
#         continue
#     print(num)


# num = 0
# while num<10:
#     num+=1
#     print(num)
# else:
#     print("This loop ended after condition became false")


# num = 0
# while True:
#     num+=1
#     print(num)
#     if num>=10:
#         break
# else:
    # print("This loop ended with condition true")