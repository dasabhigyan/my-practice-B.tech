# 13. Rectangle of #
#
# Problem Statement:
# Read the number of rows r and columns c. Print a rectangle of # with r rows and c columns.
#
# Input Format:
# Two whole numbers, each on its own line: r, then c.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# r rows, each with c # signs and no spaces.
#
# Example:
# Input:
#   2
#   5
# Output:
#   #####
#   #####
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 08 Dec 2026, 06:48 pm · Accepted · 6 / 6 tests · 1/1 points · Easy)

# Write your solution here
rows = int(input())
cols = int(input())

for i in range(rows):
    for j in range(cols):
        print("#", end = "")
    print()