# Question 17: 1 to n on one line
# Read n. Print 1 to n on ONE line with spaces. Use print(i, end=" ").
#
# Input:
# One whole number n (at least 1).
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: the numbers 1 to n, each followed by one space.
#
# Example:
# Input:
# 5
# Output:
# 1 2 3 4 5

n = int(input())

i = 1
while i <= n:
    print(i, end=" ")
    i = i + 1