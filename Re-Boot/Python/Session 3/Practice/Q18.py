# Question 18: Password check
# Keep asking for a password until the user types python. Print Wrong, try again after every wrong attempt, and Welcome at the end.
#
# Input:
# One word per line. The last word is python.
# Read each value with input() and do not print any prompt text.
#
# Output:
# Wrong, try again on its own line for every wrong word, then Welcome.
#
# Example:
# Input:
# abc
# 123
# python
# Output:
# Wrong, try again
# Wrong, try again
# Welcome

password = input()
while password != "python":
    print("Wrong, try again")
    password = input()
print("Welcome")