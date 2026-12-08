# Question 8: Do NOT run this one. Something is missing
# Do NOT run this one. Something is missing.
# What would it print?
#
# Option A:
# 1 2 3 4 5, then it stops
#
# Option B:
# 1, again and again, forever
#
# Option C:
# 1, then it stops
#
# Option D:
# Nothing is printed
#
# Answer: B (Option B)
# Explanation:
# - `i` starts at 1.
# - The condition `i <= 5` is True (`1 <= 5`), so `print(1)` runs.
# - There is no update statement like `i = i + 1` inside the loop, so `i` stays 1 forever.
# - Because `1 <= 5` remains True on every check, the loop repeats infinitely, printing `1` again and again, forever.

i = 1
while i <= 5:
    print(i)
    # Missing update (e.g., i = i + 1) causes an infinite loop