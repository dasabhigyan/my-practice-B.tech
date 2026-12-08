# 15. Sum of a list
#
# Problem Statement:
# Start with nums = [4, 8, 15, 16, 23, 42]. Print the sum of the list, using a for loop.
#
# Input Format:
# None. The list is written in your program.
#
# Output Format:
# One line: the sum.
#
# Example:
# Input:
#   (none)
# Output:
#   108
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
nums = [4,8,15,16,23,42]
total = 0
for i in nums:
    total += i
print(total)