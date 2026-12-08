# 14. Product of digits
#
# Problem Statement:
# Read a number. Print the product of its digits.
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the product of its digits.
#
# Example:
# Input:
#   234
# Output:
#   24
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
n = int(input())
product = 1
while n > 0:
    product = product * (n%10)
    n = n//10
print(product)