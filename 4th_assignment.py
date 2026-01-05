

marks = [91,84,98,83,79]
print(marks)
print ("Total =", sum (marks))
print("Average=", sum(marks)/5)


fruits = ["Apple","banana","mango","prach"]
print(fruits)

fruits.append("orange")
print(fruits)

fruits.remove("banana")
print(fruits)

# Create a dictionary to store student information
student = {
    "name": "Bilal Siddiqui",
    "age": 18,
    "class": "10th",
    "marks": 425
}

# Print values in proper format
print("----- Student Information -----")
print("Name :", student["name"])
print("Age  :", student["age"])
print("Class:", student["class"])
print("Marks:", student["marks"])


s = {"Ali":[80,90,85], "Sara":[88,92,91]}
print(s)



# Create a dictionary of students and their scores
students = {
    "Ali": 85,
    "Bilal": 78,
    "Sara": 92,
    "Ayesha": 88
}

# Display all keys
print("Student Names (Keys):")
print(students.keys())

# Display all values
print("\nStudent Scores (Values):")
print(students.values())

# Display all key-value pairs
print("\nStudent Records (Key-Value Pairs):")
print(students.items())

# Update a student's score
students.update({"Bilal": 82})

# Remove one student
students.pop("Ali")

# Display updated dictionary
print("\nUpdated Student Dictionary:")
print(students)

