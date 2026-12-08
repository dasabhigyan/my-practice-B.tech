# 8. break
#
# Question:
# for i in range(1, 10):
#     if i == 4:
#         break
#     print(i)
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A: 4
#   Option B: 1 / 2 / 3 / 5 / 6 / 7 / 8 / 9
#   Option C: 1 / 2 / 3 / 4
#   Option D: 1 / 2 / 3
#
# Answer: Option D
# Explanation: When i reaches 4, break terminates the loop immediately before print(i) executes, so only 1, 2, and 3 are printed.

for i in range(1, 10):
    if i == 4:
        break
    print(i)