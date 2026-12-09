# 9. Row-number triangle
#
# Problem Statement:
# Read n. Print a triangle with n rows, where row i is the number i written i times.
#
# Input Format:
# One whole number n, from 1 to 9.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; row i is the digit i repeated i times, with no spaces.
#
# Example:
# Input:
#   4
# Output:
#   1
#   22
#   333
#   4444
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 06:19 pm · Accepted · 6 / 6 tests · 1/1 points · Easy)

# Write your solution here
n = int(input())

for i in range(1, n + 1):
    for j in range(i):
        print(i, end = "")
    print()