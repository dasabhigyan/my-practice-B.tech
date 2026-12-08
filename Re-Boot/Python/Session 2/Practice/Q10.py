# Question 10: Even or odd
# Read a number. Print Even or Odd.
#
# Input:
# One whole number.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One word: Even or Odd.
#
# Example:
# Input:
# 14
# Output:
# Even

n = int(input())

if n % 2 == 0:
    print("Even")
else:
    print("Odd")