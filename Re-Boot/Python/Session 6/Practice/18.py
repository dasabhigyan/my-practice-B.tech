# 18. Factorial with for
#
# Problem Statement:
# Read n. Print n factorial (1 x 2 x ... x n) using a for loop.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: n factorial.
#
# Example:
# Input:
#   6
# Output:
#   720
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
n = int(input())
total = 1
for i in range(1, n + 1):
    total *= i
print(total)