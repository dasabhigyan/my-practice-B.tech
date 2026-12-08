# Question 8: An if inside an if
# What is the output of this program?
#
# Option A:
# Positive
#
# Option B:
# Negative
#
# Option C:
# Positive
# Negative
#
# Option D:
# Zero
#
# Answer: B (Option B)
# Explanation: `n = -4` makes the outer condition `n >= 0` False, so Python skips the entire nested `if/else` block inside it and jumps straight to the outer `else`, printing "Negative".

n = -4
if n >= 0:
    if n == 0:
        print("Zero")
    else:
        print("Positive")
else:
    print("Negative")