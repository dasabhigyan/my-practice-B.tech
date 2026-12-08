# Question 3: A ladder with elif. Only one branch runs
# What is the output of this program?
#
# Option A:
# C
# D
#
# Option B:
# C
#
# Option C:
# B
#
# Option D:
# D
#
# Answer: B (Option B)
# Explanation: marks = 72 is not >= 90 or >= 75, so the first two checks are False. The third check (marks >= 60) is True, so "C" prints and the rest of the ladder (including else) is skipped.

marks = 72
if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 60:
    print("C")
else:
    print("D")