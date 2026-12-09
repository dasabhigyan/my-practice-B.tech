# 16. Draw the output
#
# Question:
# Draw the output.
#
# for i in range(1, 5):
#     for j in range(i):
#         print("*", end="")
#     print()
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A:
#     *
#     **
#     ***
#   Option B:
#     ****
#     ***
#     **
#     *
#   Option C:
#     *
#     **
#     ***
#     ****
#   Option D:
#     *
#     **
#     ***
#     ****
#     *****
#
# Answer: Option C
# Explanation: The outer loop sets i from 1 to 4, and for each row i the inner loop prints "*" i times using end="" before print() moves to the next line, giving *, **, ***, and ****.

for i in range(1, 5):
    for j in range(i):
        print("*", end="")
    print()