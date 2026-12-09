# 8. Every row counts 1 to n
#
# Problem Statement:
# Read n. Print n rows, where every row counts from 1 to n.
#
# Input Format:
# One whole number n, from 1 to 9.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; each row is the digits 1 to n written together, with no spaces.
#
# Example:
# Input:
#   4
# Output:
#   1234
#   1234
#   1234
#   1234
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 06:12 pm · Accepted · Passed all test cases · 1 point · Easy)

# Write your solution here
n = int(input())
for i in range(n):
    num = 1
    for j in range(n):
        print(num, end="")
        num += 1
    print()