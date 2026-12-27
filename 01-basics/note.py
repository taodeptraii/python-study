# PYTHON STUDY NOTES - BRO CODE (SECTIONS 1 - 12)

# --- 1. VARIABLES & DATA TYPES ---
# 4 basic types: int (integer), float (floating-point), str (string), bool (True/False)
name = "Nam"
age = 19
gpa = 3.0
is_student = True   # True/False start with a capital letter

print(type(name), type(age), type(gpa), type(is_student))

# Typecasting: int(), float(), str(), bool()
# input() always returns str; cast it before doing math:
# num = int(input("Enter a number: "))
print(int("5") + 1)    # 6
print(bool(""))        # False (empty string and 0 are both False)
print(bool("False"))   # True (any non-empty string is True, even when its content is "False")

# Print strings with f-string:
print(f"Hello {name}, age: {age}")


# --- 2. ARITHMETIC OPERATORS & MATH MODULE ---
import math

x = 3.14
# Built-in functions:
print(round(x))        # 3 (defaults to rounding to the nearest integer)
print(round(x, 1))     # 3.1 (round to 1 decimal place)
# Numbers ending in .5 use Banker's rounding (to the nearest even number):
print(round(2.5))      # 2
print(round(3.5))      # 4
# Floats aren't stored with exact precision in memory, which can cause surprising results:
print(round(2.675, 2)) # 2.67 (not 2.68)
print(abs(-4))         # 4
print(pow(2, 3))       # 8
print(max(1, 2, 3), min(1, 2, 3))  # 3 1

# Functions in the math library:
print(math.pi)         # 3.14159...
print(math.sqrt(9))    # 3.0 (square root only; for nth root use x ** (1/n))
print(math.ceil(3.1))  # 4 (round up)
print(math.floor(3.9)) # 3 (round down)


# --- 3. CONDITIONAL STATEMENTS (if / elif / else) ---
# Remember indentation for code blocks inside
# Logical operators:
#   and (same as && in C++)
#   or  (same as || in C++)
#   not (same as ! in C++)
# Note: write the full condition on both sides (x == 1 or x == 2, not x == 1 or 2,
# because "2" is always evaluated as True so the condition is always true).
# Shorter way: x in (1, 2)

num = 5
is_even = (num % 2 == 0)  # Directly assign a comparison expression returning True/False

if is_even:
    print("EVEN")
else:
    print("ODD")

# elif is used when there are 3 or more branches
score = 75
if score >= 80:
    print("A")
elif score >= 60:
    print("B")
else:
    print("C")


# --- 4. CONDITIONAL EXPRESSION (TERNARY OPERATOR) ---
# Syntax: X if condition else Y
# Note: do not repeat the assignment after else (do not write else result = "ODD")
result = "EVEN" if num % 2 == 0 else "ODD"
print(result)
