# Question 28: Cubes of 1 to n
# Read n. Print the cubes of 1 to n, using a while loop.
#
# Input:
# One whole number n (at least 1).
# Read each value with input() and do not print any prompt text.
#
# Output:
# The cubes 1, 8, 27, ... up to n x n x n, each on its own line.
#
# Example:
# Input:
# 3
# Output:
# 1
# 8
# 27

n = int(input())

i = 1
while i <= n:
    print(i * i * i)
    i = i + 1