# Question 25: Odd numbers up to n
# Read n. Print the odd numbers from 1 to n, using a while loop.
#
# Input:
# One whole number n (at least 1).
# Read each value with input() and do not print any prompt text.
#
# Output:
# The odd numbers from 1 to n, each on its own line.
#
# Example:
# Input:
# 8
# Output:
# 1
# 3
# 5
# 7

n = int(input())

i = 1
while i <= n:
    if i % 2 == 1:
        print(i)
    i = i + 1