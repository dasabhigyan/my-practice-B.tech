# Question 12: Larger of two numbers
# Read two numbers. Print the larger one.
#
# Input:
# Two whole numbers, each on its own line.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: the larger number (if they are equal, print that number).
#
# Example:
# Input:
# 8
# 12
# Output:
# 12

a = int(input())
b = int(input())

if a >= b:
    print(a)
else:
    print(b)