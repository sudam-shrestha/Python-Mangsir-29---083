# Assignment 10
# students = {
#     key: {
#         k: v,
#         k: v,
#         k: v,
#     },
#     key: {
#         k: v,
#         k: v,
#         k: v,
#     },
#     key: {
#         k: v,
#         k: v,
#         k: v,
#     },
# }

# students = {
#     "Ram":{
#         "age":12,
#         "grade":6
#     },
# }

# students = {}
# MENU = """
# 1.Add Student (name,age,grade)
# 2.View all Student
# 3.Search Student by name
# 4.Delete Student by name
# 5.Exit
# """

# print(students["Ram"])

# while True:
#     print(MENU)
#     user_choice = input("Choose options(1-5): ")
#     if user_choice == "1":
#         name = input("Enter student name: ")
#         age = input("Enter student age: ")
#         grade = input("Enter student grade: ")
#         students[name] = {"age": age, "grade": grade}
#     elif user_choice == "2":
#         print(students)
#     elif user_choice == "3":
#         name = input("Enter student name: ")
#         print(students.get(name, "Data not found!"))
#     elif user_choice == "4":
#         name = input("Enter student name: ")
#         students.pop(name)
#         print("Deleted")
#     elif user_choice == "5":
#         break
#     else:
#         print("Invalid choice")



# Assignment 11
# players = {
#     "Ram":4,
#     "Shyam":6,
# }

from random import randint

players = {}

while True:
    user_choice = input("Continue to game?(y/n): ")
    if user_choice == "y":
        player_name = input("Enter your name: ")

        num = randint(1,100)
        # print(num)
        attempts = 0
        while True:
            guess = int(input("Guess between 1-100: "))
            attempts+=1
            if guess > num:
                print("Too high")
            elif guess<num:
                print("Too low")
            elif guess == num:
                print("Congratulation, you have guessed it right!")
                print(f"Attempts: {attempts}")
                players[player_name] = attempts
                break
    else:
        print(players)
        break

# ctrl ] ->4 spaces to right
# ctrl [ ->4 spaces to left


    