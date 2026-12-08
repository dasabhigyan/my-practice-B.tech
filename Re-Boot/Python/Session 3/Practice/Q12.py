# Question 12: Even numbers up to n
# Read n. Print the even numbers from 2 to n, using a while loop.
#
# Input:
# One whole number n (at least 2).
# Read each value with input() and do not print any prompt text.
#
# Output:
# The even numbers from 2 to n, each on its own line.
#
# Example:
# Input:
# 9
# Output:
# 2
# 4
# 6
# 8

n = int(input())

i = 2
while i <= n:
    print(i)
    i = i + 2