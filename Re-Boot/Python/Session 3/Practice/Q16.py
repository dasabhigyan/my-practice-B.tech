# Question 16: Numbers divisible by 3
# Read n. Print the numbers from 1 to n that are divisible by 3, using a while loop.
#
# Input:
# One whole number n (at least 3).
# Read each value with input() and do not print any prompt text.
#
# Output:
# The numbers from 1 to n that are divisible by 3, each on its own line.
#
# Example:
# Input:
# 10
# Output:
# 3
# 6
# 9

n = int(input())

i = 1
while i <= n:
    if i % 3 == 0:
        print(i)
    i = i + 1