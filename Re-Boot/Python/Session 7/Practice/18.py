# 18. Exit question
#
# Question:
# Exit question. On paper, without running it.
#
# for i in range(1, 4):
#     for j in range(i, 4):
#         print(j, end="")
#     print()
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A:
#     3
#     23
#     123
#   Option B:
#     123
#     12
#     1
#   Option C:
#     123
#     23
#     3
#   Option D:
#     1
#     12
#     123
#
# Answer: Option C
# Explanation: For each row i from 1 to 3, the inner loop prints j from i up to 3 using end="" before print() moves to a new line, producing 123, 23, and 3.

for i in range(1, 4):
    for j in range(i, 4):
        print(j, end="")
    print()