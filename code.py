# FreeCodeCamp Python Tutorial
# information (name="John Doe", age=25)

# # 1
# name = "John Doe"
# age = 25
# my_variable_name = 'freeCodeCamp'
# user_age = 30

# # 2
# print('Hello world')    # Hello world
# print('My favorite colors are', 'blue', 'green', 'red')  # My favorite colors are blue green red

# # 3
# name = 'John Doe' # Python knows this is a string
# age = 25    # Python knows this is an integer

# # 4
# my_integer_var = 10
# print('Integer: ', my_integer_var) # Integer:  10

# my_float_var = 4.50
# print('Float: ', my_float_var) # Float:  4.50

# my_complex_var = 3 + 4j
# print('Complex: ', my_complex_var) # Complex:  (3+4j)

# my_string_var = 'hello'
# print('String: ', my_string_var) # String:  hello

# my_boolean_var = True
# print('Boolean: ', my_boolean_var) # Boolean:  True

# my_set_var = {7, 5, 8}
# print('Set: ', my_set_var) # Set:  {7, 5, 8}

# my_dictionary_var = {'name': 'Alice', 'age': 25}
# print('Dictionary: ', my_dictionary_var) # Dictionary:  {'name': 'Alice', 'age': 25}

# my_tuple_var = (7, 5, 8)
# print('Tuple: ', my_tuple_var) # Tuple:  (7, 5, 8)

# my_range_var = range(5)
# print('Range: ', list(my_range_var)) # Range:  [0, 1

# my_list = [22, 'Hello world', 3.14, True]
# print(my_list) # [22, 'Hello world', 3.14, True]

# my_none_var = None
# print('None: ', my_none_var) # None:  None

# greeting = 'hi'
# greeting = 'hello'
# print(greeting) # hello

# greeting[0] = 'H'  # This will raise an error because strings are immutable in Python

# nums = [1, 2, 3]
# nums[0] = 4

# print(nums) # [4, 2, 3]

# my_var_1 = 'Hello world'
# my_var_2 = 21

# print(my_var_1) # Hello world <class 'str'>
# print(my_var_2) # 21 <class 'int'>

# isinstance('Hello world', str)  # True
# isinstance(True, bool)  # True
# isinstance(42, int)  # True
# isinstance('John Doe', int)  # True

# user_name: str = "John Doe"
# user_age: int = 24

# def greet(name: str) -> str:
#     return f'Hello, {name}, age {age}'

# print(greet(user_name, user_age)) # Hello, John Doe, age 24

# 5
# my_str_1 = "Hello"
# my_str_2 = 'World'
# my_str_3 = """This is a
# multi-line string."""
# my_str_4 = '''Another multi-line
# string 
# example.'''

# 6
int = 2
int2 = 3
exp_int = int ** int2
print(exp_int)  # 8