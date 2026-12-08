# Question 14: Squares of 1 to n
# Read n. Print the squares of 1 to n, using a while loop.
#
# Input:
# One whole number n (at least 1).
# Read each value with input() and do not print any prompt text.
#
# Output:
# The squares 1, 4, 9, ... up to n x n, each on its own line.
#
# Example:
# Input:
# 4
# Output:
# 1
# 4
# 9
# 16

n = int(input())

i = 1
while i <= n:
    print(i * i)
    i = i + 1