# 27. Squares of 1 to n
#
# Problem Statement:
# Read n. Print the squares of the numbers from 1 to n. Use a for loop.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# The squares 1, 4, 9, ... up to n x n, each on its own line.
#
# Example:
# Input:
#   4
# Output:
#   1
#   4
#   9
#   16
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Accepted · 6/6 tests passed · 20 ms · 3.2 MB · 1/1 points)

# Write your solution here
n = int(input())
for i in range(1, n + 1):
    print(i * i)