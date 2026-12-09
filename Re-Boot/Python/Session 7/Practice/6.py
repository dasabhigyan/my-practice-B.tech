# 6. Upside-down triangle
#
# Problem Statement:
# Read n. Print an upside-down triangle of stars: n stars in the first row, one fewer in each row after.
#
# Input Format:
# One whole number n, 1 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# n rows; the first has n stars, the last has 1 star, no spaces.
#
# Example:
# Input:
#   4
# Output:
#   ****
#   ***
#   **
#   *
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 06:05 pm · 1 point · Easy)

# Write your solution here
n = int(input())

for i in range(n, 0, -1):
    for j in range(i):
        print("*", end="")
    print()