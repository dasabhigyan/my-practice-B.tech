# 23. Predict the output
#
# Question:
# for i in range(3, 0, -1):
#     for j in range(i):
#         print("#", end="")
#     print()
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A:
#     ###
#     ###
#     ###
#   Option B:
#     ###
#     ##
#     #
#   Option C:
#     #
#     ##
#     ###
#   Option D:
#     ###
#     ##
#
# Answer: Option B
# Explanation: The outer loop counts i down from 3 to 1, and for each row i the inner loop prints "#" i times using end="" before print() starts a new line, producing ###, ##, and #.

for i in range(3, 0, -1):
    for j in range(i):
        print("#", end="")
    print()