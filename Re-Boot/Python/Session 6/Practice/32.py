# 32. Length of a word without len()
#
# Problem Statement:
# Read a word. Print how many letters it has. Do not use len().
#
# Input Format:
# One word.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the number of letters.
#
# Example:
# Input:
#   python
# Output:
#   6
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 07 Dec 2026, 11:39 am · 1 point · Easy)

# Write your solution here
n = input()
length = 0
for i in n:
    length += 1
print(length)