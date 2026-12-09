# 7. Every row repeats its row number
#
# Problem Statement:
# Read n. Print n rows, where row i is the number i written n times.
#
# Input Format:
# One whole number n, from 1 to 9.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; row i is the digit i repeated n times, with no spaces.
#
# Example:
# Input:
#   3
# Output:
#   111
#   222
#   333
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 06:07 pm · 1 point · Easy)

# Write your solution here
n = int(input())
for i in range(1, n + 1):
    for j in range(n):
        print(i, end="")
    print()