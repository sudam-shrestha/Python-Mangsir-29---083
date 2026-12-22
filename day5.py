# List-[], Tuple-(), Set-{}, Dictionary-{}
# names = set()

# SET-unique data, unordered, {}, set(), immutable data type(str,number,tuple)
# names = ["Ram", "Shyam", "Ram", "Hari", "Hari", "Shyam", "Ram"]
# # print(names)
# set_names = set(names)
# list_names = list(set_names)
# print(list_names)

# data = {"name", 1, ["hello","yooo"]} x


# hobbies = {"Singing", "Dancing", "Reading"}
# hobbies.add("Traveling")
# hobbies.remove("Reading")
# hobbies.discard("Reading")
# hobbies.pop()
# print(hobbies)


# all_hobbies = {
#     "Singing",
#     "Dancing",
#     "Reading",
#     "Traveling",
#     "Adventure",
#     "Sky Diving",
#     "Hiking",
# }
# ram_hobbies = {"Singing", "Dancing", "Reading"}
# shyam_hobbies = {"Traveling", "Adventure", "Reading"}

# hobbies_union = ram_hobbies.union(shyam_hobbies)
# print(hobbies_union)
# print(ram_hobbies.union(shyam_hobbies))
# print(ram_hobbies | shyam_hobbies)

# hobbies_intersection = ram_hobbies.intersection(shyam_hobbies)
# print(hobbies_intersection)
# print(ram_hobbies.intersection(shyam_hobbies))
# print(ram_hobbies & shyam_hobbies)

# print(ram_hobbies.difference(shyam_hobbies))
# print(ram_hobbies - shyam_hobbies)

# print(all_hobbies.issuperset(ram_hobbies))
# print(ram_hobbies.issubset(all_hobbies))


# Dictionary: description of single data, key:value pair, {}

# student = ["Ram", 8, 14, 3.5, 987654345, 9765434567, "KTM"]

# courses = [
#     {"name": "Laravel", "price": 1499, "duration": "1.5months"},
#     {"name": "MERN", "price": 1499, "duration": "1.5months"},
#     {"name": "Django", "price": 1499, "duration": "1.5months"},
# ]

# student = {
#     "name": "Ram",
#     "grade": 8,
#     "age": 14,
#     "gpa": 3.5,
#     "mother_number": 987654345,
#     "father_number": 976543456,
#     "address": {"city": "Dharan", "ward": 11}
# }

# print(student["name"])
# print(student.get("starts", "Web Developemt"))
# print(student.get("gpa", "No Data"))
# print(f"{student["address"]['city']}-{student["address"]['ward']}")
