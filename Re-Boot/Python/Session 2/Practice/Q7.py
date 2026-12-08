# Question 7: Indentation decides what is inside the if
# What is the output of this program?
#
# Option A:
# Hot
# Bye
#
# Option B:
# Drink water
# Bye
#
# Option C:
# Hot
# Drink water
# Bye
#
# Option D:
# Bye
#
# Answer: D (Option D)
# Explanation: `t = 15` makes `t > 30` False, so both indented `print` lines inside the `if` block are skipped. `print("Bye")` is not indented, so it sits outside the `if` and always runs.

t = 15
if t > 30:
    print("Hot")
    print("Drink water")
print("Bye")