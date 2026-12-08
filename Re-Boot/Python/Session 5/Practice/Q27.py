# 27. Sum of the factors
#
# Problem Statement:
# Read a number. Print the sum of its factors (1 and the number itself included).
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the sum of all its factors.
#
# Example:
# Input:
#   12
# Output:
#   28
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
num = int(input())
total = 0
i = 1
while num >= i:
    if num%i == 0:
        total += i
    i += 1
print(total)