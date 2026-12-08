# Question 13: Largest of three numbers
# Read three numbers. Print the largest.
#
# Input:
# Three whole numbers, each on its own line.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: the largest number.
#
# Example:
# Input:
# 4
# 9
# 7
# Output:
# 9

a = int(input())
b = int(input())
c = int(input())

largest = a

if b > largest:
    largest = b

if c > largest:
    largest = c

print(largest)