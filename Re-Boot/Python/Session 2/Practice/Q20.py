# Question 19: Exit question
# Exit question. On paper, without running it.
# What is the output of this program?
# Each option below is the complete output, line by line.
#
# Option A:
# A
# B
# D
#
# Option B:
# A
# D
#
# Option C:
# A
#
# Option D:
# B
# D
#
# Answer: B (Option B)
# Explanation: With x = 12:
# - `x % 2 == 0 and x % 3 == 0` is True (12 is divisible by both 2 and 3), so it prints "A" and skips the `elif` and `else` branches.
# - `print("D")` has no indentation, so it is outside the `if/elif/else` chain and runs next, printing "D".

x = 12
if x % 2 == 0 and x % 3 == 0:
    print("A")
elif x % 2 == 0:
    print("B")
else:
    print("C")
print("D")