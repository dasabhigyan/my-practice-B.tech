# 25. Number grid that keeps counting
#
# Problem Statement:
# Read the number of rows r and columns c. Print a grid of r rows and c columns whose numbers keep counting up from 1.
# Put one space after each number.
#
# Input Format:
# Two whole numbers, each on its own line: r, then c.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# r rows of c numbers, counting up from 1, each number followed by one space.
#
# Example:
# Input:
#   2
#   3
# Output:
#   1 2 3 
#   4 5 6
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 08:03 pm · Accepted · 6 / 6 tests · 1/1 points · Medium)

# Write your solution here
rows = int(input())
cols = int(input())
nums = 1
for i in range (rows):
    for j in range (cols):
        print(nums, end = " ")
        nums += 1
    print()