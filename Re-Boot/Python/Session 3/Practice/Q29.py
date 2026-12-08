# Question 29: From b down to a
# Read a and b. Print the numbers from b down to a, using a while loop.
#
# Input:
# Two whole numbers, each on its own line: a, then b (a is not bigger than b).
# Read each value with input() and do not print any prompt text.
#
# Output:
# The numbers from b down to a, each on its own line.
#
# Example:
# Input:
# 3
# 6
# Output:
# 6
# 5
# 4
# 3

a = int(input())
b = int(input())

i = b
while i >= a:
    print(i)
    i = i - 1