# PYTHON STUDY NOTES - BRO CODE (SECTIONS 3 - 4)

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
