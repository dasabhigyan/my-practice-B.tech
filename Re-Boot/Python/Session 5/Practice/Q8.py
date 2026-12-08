# 8. Count the digits
#
# Problem Statement:
# Read a number. Print how many digits it has. Use a while loop.
#
# Input Format:
# One positive whole number.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the number of digits.
#
# Example:
# Input:
#   90210
# Output:
#   5
#
# Constraints:
# Time limit: 2000 ms | Memory: 256 MB

# Write your solution here
n = int(input())
count = 0
while n > 0:
    count += 1
    n = n // 10
print(count)