# Challenge 1: List Manipulation

# Create a list of 5 fruits.
fruits = ["apple", "banana", "mango", "carrot", "avocado"]
# Add a new fruit to the end of the list.
fruits.append("pineapple")
# Print the list after each modification.
print(fruits)
# Remove the first fruit in the list.
fruits.remove("apple")
# Print the list after each modification.
print(fruits)



# Challenge 2: Tuple Exploration

# Create a tuple with 4 elements
students = ("Simon", "Abby", "Trina", "Milkah")


# Try to add or remove elements 
# students.append("Margret")
# print(students)
# students.remove("Milkah")
# print(students)

# Create a new tuple by concatenating two tuples.
fruits = ("apple", "banana", "mango", "carrot", "avocado")
# Print the resulting tuple.
print(fruits + students)

# Challenge 3: Dictionary Key-Value Pair Operations

# Create a dictionary with at least 3 key-value pairs
student = {
"name": "Milkah",
"age": 21,
"height": 5.3
}


# Add a new key-value pair to the dictionary.
student["hobby"] = "reading"
print(student)

# Update an existing key-value pair.
student["height"] = 5.5
print(student)

# Retrieve and print a value using a key.
print(student["age"])

# Delete a key-value pair.
del student["name"]
print(student)


# Challenge 4: Mixed Data Structures


# Create a list of dictionaries, where each dictionary represents a student.
students = [

    {"name": "Trina",
      "age": 21,
      "subjects": ["Python", "JavaScript", "React"]},

    {"name": "Albert",
      "age": 23,
      "subjects": ["English", "Swahili", "French"]},

    {"name": "George",
      "age": 30,
      "subjects": ["C+", "Java", "Go"]}
]

# For each student, print the name and age, then list their subjects.
for student in students:
    print("name:", student["name"])

    print("age:", student["age"])

    print("subjects:", ", " .join(student["subjects"]))
    print()
    

# Modify a student's subject list (add or remove a subject).
students[0]["subjects"].append("Vue")
print(students[0])

students[2]["subjects"].remove("Java")
print(students[2])

