# Question 6: The condition is false at the start
# The condition is false at the start.
# What is the output of this program?
# Each option below is the complete output, line by line.
#
# Option A:
# 10
#
# Option B:
# 5
# End
#
# Option C:
# 10
# End
#
# Option D:
# End
#
# Answer: D (Option D)
# Explanation:
# - `i` starts at 10.
# - The loop condition `i < 5` is checked first: `10 < 5` is False from the start, so the indented loop body (`print(i)` and `i = i + 1`) never executes.
# - `print("End")` is outside the `while` loop, so it runs once and prints `End`.

i = 10
while i < 5:
    print(i)
    i = i + 1
print("End")