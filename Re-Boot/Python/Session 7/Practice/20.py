# 20. Each row counts down to 1
#
# Problem Statement:
# Read n. Print n rows, where row i counts down from i to 1.
#
# Input Format:
# One whole number n, from 1 to 9.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; row i is the digits i down to 1 written together, with no spaces.
#
# Example:
# Input:
#   4
# Output:
#   1
#   21
#   321
#   4321
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
n = int(input())

for i in range(1, n + 1):
    for j in range(i, 0, -1):
        print(j, end="")
    print()