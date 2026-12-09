# 21. Triangle of #
#
# Problem Statement:
# Read n. Print a triangle of # with n rows, where row i has i # signs.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; row i has i # signs and no spaces.
#
# Example:
# Input:
#   3
# Output:
#   #
#   ##
#   ###
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 07:44 pm · Accepted · 6 / 6 tests · 1/1 points · Easy)

# Write your solution here
n = int(input())
for i in range(1,n+1):
    for j in range(i):
        print("#", end = "")
    print()