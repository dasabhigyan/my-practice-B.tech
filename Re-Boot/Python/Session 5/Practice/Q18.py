# 18. Greatest common divisor
#
# Problem Statement:
# Read two numbers. Print their greatest common divisor: the largest number that divides both.
#
# Input Format:
# Two positive whole numbers, each on its own line.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the greatest common divisor.
#
# Example:
# Input:
#   12
#   18
# Output:
#   6
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (6/6 tests passed · 18 ms · 3.3 MB)

# Write your solution here
n1 = int(input())
n2 = int(input())
gcd = 1
i = min(n1, n2)
while i >= 1:
    if n1%i == 0 and n2%i == 0:
        gcd = i
        break
    i -= 1
print(gcd)