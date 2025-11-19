#Introduction to Python Functions
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))

def printDectionary(d):
    for key, value in d.items():
        print(key + ":", value)

student_info = {
    "name": "Bob",  
    "age": 22,
    "major": "Computer Science"
}
printDectionary(student_info)

def sum_numbers(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

num_list = [1, 2, 3, 4, 5]
print("Sum:", sum_numbers(num_list))

def child(child1, child2, child3):
    print("The youngest child is " + child3)

child("Emil", "Tobias", "Linus")
