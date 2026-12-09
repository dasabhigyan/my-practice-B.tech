# 26. Upside-down counting triangle
#
# Problem Statement:
# Read n. Print n rows: the first row counts 1 to n, and each row after has one number fewer.
#
# Input Format:
# One whole number n, from 1 to 9.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; the first is the digits 1 to n, the last is just 1, with no spaces.
#
# Example:
# Input:
#   4
# Output:
#   1234
#   123
#   12
#   1
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
n = int(input())

for i in range(n):
    for j in range(1, n - i + 1):
        print(j, end="")
    print()