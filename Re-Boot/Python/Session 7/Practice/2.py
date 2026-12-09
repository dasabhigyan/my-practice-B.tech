    # 2. Predict the output
#
# Question:
# for i in range(4):
#     print("*", end="")
# print()
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A: * on 4 separate lines
#   Option B: *****
#   Option C: ***
#   Option D: ****
#
# Answer: Option D (****)
# Explanation: range(4) runs 4 times, and print("*", end="") prints "*" without adding newlines or spaces between them, producing **** on one line before print() finishes the line.

for i in range(4):
    print("*", end="")
print()