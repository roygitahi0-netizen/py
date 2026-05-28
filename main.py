# Empty list
my_list = []

# List with elements
fruits = ['apple', 'banana', 'cherry']
numbers = [1, 2, 3, 4, 5]
mixed = [1, 'hello', 3.14, True]
fruits = ['apple', 'banana', 'cherry', 'date']
print(fruits[0])    # First element: apple
print(fruits[2])    # Third element: cherry
print(fruits[-1])   # Last element: date

fruits = ['apple', 'banana']
fruits.append('cherry')
print(fruits)  # Output: ['apple', 'banana', 'cherry']

# Add multiple items
fruits.extend(['date', 'elderberry'])
print(fruits)  # Output: ['apple', 'banana', 'cherry', 'date', 'elderberry']

fruits = ['apple', 'banana', 'cherry', 'date']

# Remove by value
fruits.remove('banana')
print(fruits)  # Output: ['apple', 'cherry', 'date']

# Remove by index
removed = fruits.pop(1)  # Removes and returns item at index 1
print(removed)  # Output: cherry
print(fruits)   # Output: ['apple', 'date']

# Remove last item
fruits.pop()
print(fruits)  # Output: ['apple']

# Remove by index using del
fruits = ['apple', 'banana', 'cherry']
del fruits[0]
print(fruits)  # Output: ['banana', 'cherry']

fruits = ['apple', 'banana', 'cherry']

# Basic iteration
for fruit in fruits:
    print(fruit)

# With index
for i in range(len(fruits)):
    print(f"{i}: {fruits[i]}")

# Using enumerate (most Pythonic)
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
    
    numbers = [1, 2, 3, 4, 5]

# Method 1: Using reverse() (modifies original list)
numbers.reverse()
print(numbers)  # Output: [5, 4, 3, 2, 1]

# Method 2: Using slicing (creates new list)
numbers = [1, 2, 3, 4, 5]
reversed_numbers = numbers[::-1]
print(reversed_numbers)  # Output: [5, 4, 3, 2, 1]
print(numbers)           # Original unchanged: [1, 2, 3, 4, 5]

# Method 3: Using reversed() (returns iterator)
numbers = [1, 2, 3, 4, 5]
for num in reversed(numbers):
    print(num)  # Prints: 5, 4, 3, 2, 1
    
    # Create a list
shopping_list = ['milk', 'eggs', 'bread']
print(f"Initial list: {shopping_list}")

# Add items
shopping_list.append('butter')
print(f"After adding butter: {shopping_list}")

# Remove an item
shopping_list.remove('eggs')
print(f"After removing eggs: {shopping_list}")

# Print by index
print(f"First item: {shopping_list[0]}")

# Iterate over list
print("Shopping list:")
for item in shopping_list:
    print(f"- {item}")

# Reverse the list
shopping_list.reverse()
print(f"Reversed list: {shopping_list}")