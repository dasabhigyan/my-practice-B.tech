# 28. Count the letter a
#
# Problem Statement:
# Read a word. Print how many times the letter a appears in it.
#
# Input Format:
# One word in small letters.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: how many times a appears.
#
# Example:
# Input:
#   banana
# Output:
#   3
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 07 Dec 2026, 11:24 am · 1 point · Easy)

# Write your solution here
n = input()
count = 0
for i in n:
    if i == "a":
        count += 1
print(count)