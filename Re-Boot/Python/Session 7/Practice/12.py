# 12. Square of stars
#
# Problem Statement:
# Read n. Print a square of stars with n rows and n columns.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows, each with n stars and no spaces.
#
# Example:
# Input:
#   3
# Output:
#   ***
#   ***
#   ***
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 06:40 pm · Accepted · 6 / 6 tests · 1/1 points · Easy)

# Write your solution here
n = int(input())
for i in range(n):
    for j in range(n):
        print("*", end = "")
    print()