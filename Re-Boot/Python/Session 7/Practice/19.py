# 19. Predict the output
#
# Question:
# for i in range(2):
#     for j in range(3):
#         print(i + j, end=" ")
#     print()
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A:
#     0 1
#     1 2
#     2 3
#   Option B:
#     0 1 2
#     0 1 2
#   Option C:
#     0 1 2
#     1 2 3
#   Option D:
#     1 2 3
#     2 3 4
#
# Answer: Option C
# Explanation: The outer loop runs i for 0 and 1, and for each i the inner loop prints i + j for j in 0, 1, 2 separated by spaces before print() starts a new line, producing "0 1 2" on the first line and "1 2 3" on the second line.

for i in range(2):
    for j in range(3):
        print(i + j, end=" ")
    print()