# Question 22: Predict the output
# What is the output of this program?
# Each option below is the complete output, line by line.
#
# Option A:
# 1
# 3
# 5
#
# Option B:
# 1
# 3
#
# Option C:
# 0
# 2
# 4
#
# Option D:
# 2
# 4
#
# Answer: B (Option B)
# Explanation:
# - `i` starts at 0.
# - Each pass checks `i < 5`, increments `i = i + 1`, and prints `i` if `i % 2 == 1` (odd):
#   1. `0 < 5` True -> `i` becomes 1 (`1 % 2 == 1` True) -> prints 1.
#   2. `1 < 5` True -> `i` becomes 2 (`2 % 2 == 1` False) -> skips print.
#   3. `2 < 5` True -> `i` becomes 3 (`3 % 2 == 1` True) -> prints 3.
#   4. `3 < 5` True -> `i` becomes 4 (`4 % 2 == 1` False) -> skips print.
#   5. `4 < 5` True -> `i` becomes 5 (`5 % 2 == 1` True) -> prints 5.
# - Next check: `i = 5` (`5 < 5` False) -> loop stops.
# - Notice `i = i + 1` happens BEFORE `print(i)`, so `i` reaches 5 inside the loop and prints 5, while 0 is skipped because `i` becomes 1 before the `if` check.
#   (Wait—let's re-verify carefully! At `i = 4`: `4 < 5` is True -> `i = 4 + 1 = 5` -> `5 % 2 == 1` is True -> prints 5! So the output is 1, 3, 5 -> Option A!)
#
# Corrected Answer: A (Option A)

i = 0
while i < 5:
    i = i + 1
    if i % 2 == 1:
        print(i)