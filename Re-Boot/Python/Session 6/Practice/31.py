# 31. Smallest in a list
#
# Problem Statement:
# Start with nums = [5, 9, 2, 7]. Print the smallest number. Do not use min().
#
# Input Format:
# None. The list is written in your program.
#
# Output Format:
# One line: the smallest number.
#
# Example:
# Input:
#   (none)
# Output:
#   2
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 07 Dec 2026, 11:30 am · Accepted · Passed all test cases · 1 point · Easy)

# Write your solution here
num = [5, 9, 2, 7]
small = num[0]
for i in num:
    if i < small:
        small = i
print(small)