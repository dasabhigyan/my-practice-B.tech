# Question 139: Find Modulo of two numbers
# Given two numbers x and y, calculate the remainder when x is divided by y
# without using the modulo (%) operator.
# The result should be returned as a float and rounded to 1 decimal place.
#
# Input:
# Two numbers x and y (integers or floating-point numbers, positive or negative).
#
# Output:
# Print the remainder as a float, rounded to 1 decimal place.
#
# Example 1:
# Input:
# 20.5
# -6.2
# Output:
# -4.3
#
# Example 2:
# Input:
# 3
# 5
# Output:
# 3.0

# Read inputs as float so both integers (like 3) and decimals (like 20.5) parse cleanly
x = float(input())
y = float(input())

# Floor division rounds toward negative infinity
q = x // y

# Compute remainder without %
rem = x - (q * y)

# Round to 1 decimal place and normalize -0.0 to 0.0
rem = round(rem, 1) + 0.0

print(rem)