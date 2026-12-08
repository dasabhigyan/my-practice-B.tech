# 28. Perfect number
#
# Problem Statement:
# A perfect number equals the sum of its factors, not counting itself.
# For example, 6 = 1 + 2 + 3. Read a number and print Perfect or Not perfect.
#
# Input Format:
# One whole number, 2 or more.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: Perfect or Not perfect.
#
# Examples:
# Example 1:
#   Input: 6
#   Output: Perfect
#
# Example 2:
#   Input: 8
#   Output: Not perfect
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB

# Write your solution here
n = int(input())
i = 1
total = 0
while i < n:
    if n % i == 0:
        total += i
    i += 1
if total == n:
    print("Perfect")
else:
    print("Not perfect")