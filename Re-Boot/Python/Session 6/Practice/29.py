# 29. How many are greater than 6
#
# Problem Statement:
# Start with nums = [3, 8, 12, 5, 10]. Print how many numbers are greater than 6.
#
# Input Format:
# None. The list is written in your program.
#
# Output Format:
# One line: the count.
#
# Example:
# Input:
#   (none)
# Output:
#   3
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Last saved · 07 Dec 2026, 11:25 am · 1 point · Easy)

# Write your solution here
nums = [3, 8, 12, 5, 10]
count = 0
for i in nums:
    if i > 6:
        count += 1
print(count)