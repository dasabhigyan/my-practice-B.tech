# Question 17: Is it a triangle?
# Read three sides. Print Triangle if every two sides add up to more than the third side, otherwise Not a triangle.
#
# Input:
# Three whole numbers, each on its own line: the three sides.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: Triangle or Not a triangle.
#
# Example 1:
# Input:
# 3
# 4
# 8
# Output:
# Not a triangle
#
# Example 2:
# Input:
# 3
# 4
# 5
# Output:
# Triangle

a = int(input())
b = int(input())
c = int(input())

if (a + b > c) and (b + c > a) and (a + c > b):
    print("Triangle")
else:
    print("Not a triangle")