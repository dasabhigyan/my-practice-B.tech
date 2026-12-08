# 9. Sum of digits
#
# Problem Statement:
# Read a number. Print the sum of its digits. Use a while loop.
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the sum of its digits.
#
# Example:
# Input:
#   9875
# Output:
#   29
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
n = int(input())
total = 0
while n > 0:
    total = total + (n % 10)
    n = n // 10
print(total)