# Question 11: Print n down to 1
# Read n. Print n down to 1, using a while loop.
#
# Input:
# One whole number n (at least 1).
# Read each value with input() and do not print any prompt text.
#
# Output:
# The numbers n down to 1, each on its own line.
#
# Example:
# Input:
# 4
# Output:
# 4
# 3
# 2
# 1

n = int(input())

while n >= 1:
    print(n)
    n = n - 1