# Question 9: Positive, negative or zero
# Read a number. Print Positive, Negative or Zero.
#
# Input:
# One whole number.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One word: Positive, Negative or Zero.
#
# Example:
# Input:
# -5
# Output:
# Negative

n = int(input())

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")