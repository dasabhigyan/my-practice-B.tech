# 10. Counting triangle
#
# Problem Statement:
# Read n. Print a triangle with n rows, where row i counts from 1 to i.
#
# Input Format:
# One whole number n, from 1 to 9.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; row i is the digits 1 to i written together, with no spaces.
#
# Example:
# Input:
#   4
# Output:
#   1
#   12
#   123
#   1234
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 06:24 pm · Accepted · 6 / 6 tests · 1/1 points · Easy)

# Write your solution here
n = int(input())
for i in range(1, n+1):
    num = 1
    for j in range(i):
        print(num, end = "")
        num += 1
    print()