# Question 29: Smallest of three numbers
# Read three numbers. Print the smallest.
#
# Input:
# Three whole numbers, each on its own line.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: the smallest number.
#
# Example:
# Input:
# 4
# 9
# 7
# Output:
# 4

a = int(input())
b = int(input())
c = int(input())

smallest = a
if b < smallest:
    smallest = b
if c < smallest:
    smallest = c

print(smallest)