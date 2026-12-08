# Question 3: Count down
# Count down.
# What is the output of this program?
# Each option below is the complete output, line by line.
#
# Option A:
# 5
# Go
# 4
# Go
# 3
# Go
# 2
# Go
# 1
# Go
#
# Option B:
# 5
# 4
# 3
# 2
# 1
# 0
# Go
#
# Option C:
# 5
# 4
# 3
# 2
# 1
#
# Option D:
# 5
# 4
# 3
# 2
# 1
# Go
#
# Answer: D (Option D)
# Explanation:
# - `n` starts at 5.
# - Indented inside the `while n > 0:` loop are `print(n)` and `n = n - 1`, so it prints 5, 4, 3, 2, 1 and stops when `n` reaches 0 (`0 > 0` is False).
# - `print("Go")` is not indented, so it sits outside the `while` loop and runs once after the loop finishes, printing "Go" at the end.

n = 5
while n > 0:
    print(n)
    n = n - 1
print("Go")