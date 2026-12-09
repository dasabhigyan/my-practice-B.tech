# 3. Draw the output
#
# Question:
# for i in range(3):
#     for j in range(4):
#         print("*", end="")
#     print()
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A:
#     ****
#     ****
#     ****
#   Option B:
#     ************
#   Option C:
#     ****
#   Option D:
#     ***
#     ***
#     ***
#     ***
#
# Answer: Option A
# Explanation: The outer loop runs 3 times (3 rows) and the inner loop prints "*" 4 times per row using end="", followed by print() to start a new line after each row.

for i in range(3):
    for j in range(4):
        print("*", end="")
    print()