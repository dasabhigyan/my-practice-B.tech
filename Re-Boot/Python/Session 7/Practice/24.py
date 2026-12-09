# 24. Predict the output
#
# Question:
# for i in range(1, 4):
#     print(str(i) * 3)
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A:
#     111
#     222
#     333
#   Option B:
#     123
#     123
#     123
#   Option C:
#     111
#     222
#     333
#     444
#   Option D:
#     3
#     6
#     9
#
# Answer: Option A
# Explanation: The loop runs for i = 1, 2, 3, and str(i) * 3 repeats each digit as a string 3 times on its own line, producing 111, 222, and 333.

for i in range(1, 4):
    print(str(i) * 3)