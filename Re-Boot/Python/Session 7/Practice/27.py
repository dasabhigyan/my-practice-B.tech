# 27. Square of stars with spaces
#
# Problem Statement:
# Read n. Print an n by n square of stars with a space after each star.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; each row is n stars, each star followed by one space.
#
# Example:
# Input:
#   3
# Output:
#   * * * 
#   * * * 
#   * * *
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 10:07 pm · Accepted · 6 / 6 tests · 1/1 points · Easy)

# Write your solution here
n = int(input())
for i in range(n):
    for j in range(n):
        print("*", end = " ")
    print()