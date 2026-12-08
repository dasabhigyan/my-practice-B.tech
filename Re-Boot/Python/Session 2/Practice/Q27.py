# Question 27: Remove the minus sign
# Read a number. Print it without its minus sign. Do not use abs().
#
# Input:
# One whole number.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: the number without its minus sign.
#
# Example:
# Input:
# -9
# Output:
# 9

n = int(input())

if n < 0:
    print(-n)
else:
    print(n)