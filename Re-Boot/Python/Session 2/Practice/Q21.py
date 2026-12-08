# Question 21: Predict the output
# What is the output of this program?
# Each option below is the complete output, line by line.
#
# Option A:
# yes
#
# Option B:
# no
#
# Option C:
# yes no
#
# Option D:
# True
#
# Answer: A (Option A)
# Explanation: With n = 10:
# - `n % 2 == 0` is True (10 divided by 2 leaves remainder 0).
# - `n % 5 == 0` is True (10 divided by 5 leaves remainder 0).
# - Because both conditions joined by `and` are True, the `if` block runs and prints "yes", skipping the `else` block.

n = 10
if n % 2 == 0 and n % 5 == 0:
    print("yes")
else:
    print("no")