# 15. Watch i and j
#
# Question:
# Watch i and j.
#
# for i in range(1, 3):
#     for j in range(1, 4):
#         print(i, j)
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A:
#     1 1
#     2 1
#     1 2
#     2 2
#     1 3
#     2 3
#   Option B:
#     1 1
#     1 2
#     2 1
#     2 2
#   Option C:
#     1 1
#     1 2
#     1 3
#     1 4
#     2 1
#     2 2
#     2 3
#     2 4
#   Option D:
#     1 1
#     1 2
#     1 3
#     2 1
#     2 2
#     2 3
#
# Answer: Option D
# Explanation: The outer loop sets i to 1 and then 2, and for each i the inner loop runs j from 1 to 3, printing "i j" on each line (1 1, 1 2, 1 3, 2 1, 2 2, 2 3).

for i in range(1, 3):
    for j in range(1, 4):
        print(i, j)