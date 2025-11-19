# ========== 1. LIST ==========
# Ordered, mutable, allows duplicates
# Created with square brackets []

fruits = ["apple", "banana", "cherry", "apple"]
print("List:", fruits)

# Accessing elements (zero-indexed)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

# Modifying lists
fruits.append("orange")  # Add to end
fruits[1] = "blueberry"  # Change element
fruits.remove("apple")   # Remove first occurrence
print("Modified list:", fruits)

# List slicing
numbers = [0, 1, 2, 3, 4, 5]
print("Slice [1:4]:", numbers[1:4])  # [1, 2, 3]

# Useful list methods
print("Length:", len(fruits))
print("Is 'cherry' in list?", "cherry" in fruits)


# ========== 2. TUPLE ==========
# Ordered, immutable, allows duplicates
# Created with parentheses ()

coordinates = (10, 20, 30)
print("\nTuple:", coordinates)

# Accessing elements (same as lists)
print("First coordinate:", coordinates[0])

# Tuples are immutable - this would cause an error:
# coordinates[0] = 15  # TypeError!

# Useful for fixed data
person = ("John", 25, "Engineer")
name, age, job = person  # Unpacking
print(f"Name: {name}, Age: {age}, Job: {job}")

# Single element tuple needs a comma
single = (5,)  # Without comma, it's just an int
print("Single element tuple:", single)


# ========== 3. SET ==========
# Unordered, mutable, NO duplicates
# Created with curly braces {} or set()

unique_numbers = {1, 2, 3, 3, 4, 5, 5}
print("\nSet (duplicates removed):", unique_numbers)

# Adding and removing
unique_numbers.add(6)
unique_numbers.remove(2)
print("Modified set:", unique_numbers)

# Set operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print("Union:", set_a | set_b)           # {1, 2, 3, 4, 5, 6}
print("Intersection:", set_a & set_b)    # {3, 4}
print("Difference:", set_a - set_b)      # {1, 2}

# Sets are great for removing duplicates
items = [1, 2, 2, 3, 3, 3, 4]
unique_items = list(set(items))
print("Removed duplicates:", unique_items)


# ========== 4. DICTIONARY ==========
# Key-value pairs, unordered, mutable
# Keys must be unique, created with {}


student = {
    "name": "Alice",
    "age": 20,
    "grade": "A",
    "courses": ["Math", "Physics"]
}
print("\nDictionary:", student)

# Accessing values
print("Student name:", student["name"])
print("Age:", student.get("age"))  # Safer method

# Adding/modifying
student["email"] = "alice@email.com"  # Add new key
student["age"] = 21                    # Update existing
print("Updated:", student)

# Dictionary methods
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

# Looping through dictionary
for key, value in student.items():
    print(f"{key}: {value}")

# Checking if key exists
if "grade" in student:
    print("Grade found:", student["grade"])


# ========== QUICK COMPARISON ==========
print("\n" + "="*50)
print("COMPARISON:")
print("List:   [1, 2, 2, 3]   - Ordered, mutable, allows duplicates")
print("Tuple:  (1, 2, 2, 3)   - Ordered, immutable, allows duplicates")
print("Set:    {1, 2, 3}      - Unordered, mutable, NO duplicates")
print("Dict:   {'a': 1, 'b': 2} - Key-value pairs, mutable")



sample_set_A= {"Yellow", "Orange", "Black"}
sample_set_B= {"Black", "Blue", "Yellow"}

# Exercise 1: Return a set of elements present in Set A or B, but not both
sample_set_C = sample_set_A.symmetric_difference(sample_set_B)
print("Exercise 1:", sample_set_C)
# Exercise 2: Check if two sets have any elements in common. If yes, display the common elements

common_elements = sample_set_A.intersection(sample_set_B)
print("Exercise 2:", common_elements)


# Exercise 3: Update setA by adding items from setB, except common items
set_A= {"Yellow", "Orange", "Black"}
set_B= {"Black", "Blue", "Yellow"}
set_A.difference_update(set_B)
print("Exercise 3:", set_A)

# Exercise 4: Remove items from setA that are not common to both set_A and set_B
set_A= {"Yellow", "Orange", "Black"}
set_B= {"Black", "Blue", "Yellow"}
set_A.intersection_update(set_B)
print("Exercise 4:", set_A)