# PYTHON STUDY NOTES - BRO CODE (SECTIONS 3 - 6)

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


# --- 5. WHILE LOOPS ---
# Syntax: while condition:  -> runs as long as the condition is True
# Remember to change the variable inside the loop, otherwise it loops forever

count = 1
while count <= 5:
    print(count)
    count += 1            # 1 2 3 4 5

# while not: the loop runs while the condition is False
# Useful for "keep asking until the input is valid" patterns
# name = ""
# while not name:
#     name = input("Enter your name: ")
total = 0
while not total >= 10:
    total += 3
print(total)              # 12

# while True: infinite loop, must be exited with break
# break: stop the loop immediately
# continue: skip the rest of this round and go to the next one
n = 0
while True:
    n += 1
    if n == 2:
        continue          # skip printing 2
    if n > 4:
        break             # exit the loop
    print(n)              # 1 3 4


# --- 6. FOR LOOPS ---
# Syntax: for item in iterable:
# range(stop) -> 0 to stop-1 | range(start, stop) | range(start, stop, step)
for i in range(5):
    print(i)              # 0 1 2 3 4

for i in range(1, 6):
    print(i)              # 1 2 3 4 5

for i in range(0, 10, 2):
    print(i)              # 0 2 4 6 8

# Looping over a string
for ch in "Python":
    print(ch)             # P y t h o n

# Counting down: reversed() or a negative step
for i in reversed(range(1, 6)):
    print(i)              # 5 4 3 2 1

for i in range(5, 0, -1):
    print(i)              # 5 4 3 2 1
