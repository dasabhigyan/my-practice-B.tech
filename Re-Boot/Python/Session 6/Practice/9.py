# 9. continue
#
# Question:
# for i in range(1, 6):
#     if i == 3:
#         continue
#     print(i)
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A: 1 / 2 / 3 / 4 / 5
#   Option B: 1 / 2
#   Option C: 1 / 2 / 4 / 5
#   Option D: 3
#
# Answer: Option C
# Explanation: When i == 3, continue skips print(i) for that iteration and proceeds to 4 and 5, printing 1, 2, 4, and 5.

for i in range(1, 6):
    if i == 3:
        continue
    print(i)