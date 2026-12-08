# 5. A total box with for
#
# Question:
# A total box with for.
#
# total = 0
# for i in range(1, 5):
#     total = total + i
# print(total)
#
# What is the output of this program?
# Options: A) 15 | B) 4 | C) 6 | D) 10
#
# Answer: D (10)
# Explanation: range(1, 5) iterates through 1, 2, 3, and 4, accumulating 1 + 2 + 3 + 4 = 10 before printing.

total = 0
for i in range(1, 5):
    total = total + i
print(total)