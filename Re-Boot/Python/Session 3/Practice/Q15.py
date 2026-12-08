# Question 15: Every number from a to b
# Read a and b. Print every number from a to b, using a while loop.
#
# Input:
# Two whole numbers, each on its own line: a, then b (a is not bigger than b).
# Read each value with input() and do not print any prompt text.
#
# Output:
# The numbers from a to b, each on its own line.
#
# Example:
# Input:
# 3
# 7
# Output:
# 3
# 4
# 5
# 6
# 7

a = int(input())
b = int(input())

i = a
while i <= b:
    print(i)
    i = i + 1