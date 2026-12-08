# Question 24: Divisible by 7
# Read a number. Print Divisible by 7 or Not divisible by 7.
#
# Input:
# One whole number.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: Divisible by 7 or Not divisible by 7.
#
# Example:
# Input:
# 49
# Output:
# Divisible by 7

n = int(input())

if n % 7 == 0:
    print("Divisible by 7")
else:
    print("Not divisible by 7")