# 11. Draw the output
#
# Question:
# for i in range(1, 5):
#     for j in range(1, i + 1):
#         print(j, end="")
#     print()
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A:
#     1234
#     123
#     12
#     1
#   Option B:
#     1
#     12
#     123
#   Option C:
#     1
#     22
#     333
#     4444
#   Option D:
#     1
#     12
#     123
#     1234
#
# Answer: Option D
# Explanation: The outer loop runs i from 1 to 4, and the inner loop prints j from 1 to i on each line using end="" before print() starts a new line, producing 1, 12, 123, and 1234.

for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end="")
    print()