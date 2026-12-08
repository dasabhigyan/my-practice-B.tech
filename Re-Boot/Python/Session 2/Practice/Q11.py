# Question 11: Can vote
# Read an age. Print Can vote if it is 18 or more, otherwise Cannot vote.
#
# Input:
# One whole number: the age.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: Can vote or Cannot vote.
#
# Example:
# Input:
# 17
# Output:
# Cannot vote

age = int(input())

if age >= 18:
    print("Can vote")
else:
    print("Cannot vote")