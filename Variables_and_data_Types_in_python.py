'''
Variables and Data Types in Python

What are Variables?

Variables are used to store data that can be used and manipulated in a program.
A variable is created when you assign a value to it using the = operator.
Example:
'''
name = "Prince"
age = 20
height = 5.8


'''
Variable Naming Rules

 . Variable names can contain letters, numbers, and underscores.
 . Variable names must start with a letter or underscore.
 . Variable names are case-sensitive.
 . Avoid using Python keywords as variable names (e.g., print, if, else).

Best Practices

 . Use descriptive names that reflect the purpose of the variable.
 . Use lowercase letters for variable names.
 . Separate words using underscores for readability (e.g., first_name, total_amount).

Data Types in Python
Python supports several built-in data types:

 . Integers (int): Whole numbers (e.g., 10, -5).
 . Floats (float): Decimal numbers (e.g., 3.14, -0.001).
 . Strings (str): Text data enclosed in quotes (e.g.,         "Hello",   'Python').
 . Booleans (bool): Represents True or False.
 . Lists: Ordered, mutable collections (e.g., [1, 2, 3]).
 . Tuples: Ordered, immutable collections (e.g., (1, 2, 3)).
 . Sets: Unordered collections of unique elements (e.g., {1, 2, 3}).
 . Dictionaries: Key-value pairs (e.g., {"name": "Alice", "age": 25}).


Checking Data Types

  . Use the type() function to check the data type of a variable

  '''

print(type(56))       # Output: <class 'int'>
print(type("Hello"))  # Output: <class 'str'>



# globale variable that can be access throught the program.

total=0     
def newYearCollection(v):
    global total
    amt=100  # Local variable can't be access from out of block
    amt+=v
    total=total+v
    print("Total = ",total)         # try tp access global variable outside the block of funtion.
    print("AMT =",amt)              # try to access local vriable outside their block.

    
newYearCollection(500)      # amt = 600 ,   total= 500
newYearCollection(1000)     # amt = 1100,   total= 1500