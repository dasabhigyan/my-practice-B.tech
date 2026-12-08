# Question 10: Print 1 to n
# Read n. Print 1 to n, using a while loop.
#
# Input:
# One whole number n (at least 1).
# Read each value with input() and do not print any prompt text.
#
# Output:
# The numbers 1 to n, each on its own line.
#
# Example:
# Input:
# 4
# Output:
# 1
# 2
# 3
# 4

n = int(input())

i = 1
while i <= n:
    print(i)
    i = i + 1