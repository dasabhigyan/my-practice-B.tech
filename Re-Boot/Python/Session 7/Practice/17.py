# 17. Multiplication grid
#
# Problem Statement:
# Read n. Print an n by n multiplication grid: the number in row i, column j is i x j.
# Put one space after each number.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; row i is i x 1, i x 2, ... i x n, each number followed by one space.
#
# Example:
# Input:
#   3
# Output:
#   1 2 3 
#   2 4 6 
#   3 6 9 
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 07:04 pm · Accepted · 6 / 6 tests · 1/1 points · Medium)

# Write your solution here
n = int(input())
for i in range(1,n+1):
    for j in range(1,n+1):
        print(i*j, end = " ")
    print()