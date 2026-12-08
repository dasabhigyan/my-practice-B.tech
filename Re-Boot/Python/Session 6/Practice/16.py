# 16. Largest in a list
#
# Problem Statement:
# Start with nums = [12, 45, 7, 33]. Print the largest number. Do not use max().
#
# Input Format:
# None. The list is written in your program.
#
# Output Format:
# One line: the largest number.
#
# Example:
# Input:
#   (none)
# Output:
#   45
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB
# Hint from class: P7: start with biggest = nums[0].

# Write your solution here
nums = [12,45,7,33]
big = nums[0]
for i in nums:
    if i > big:
        big = i
print(big)