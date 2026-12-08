# Question 4: Three separate ifs. Look carefully: there is no elif
# What is the output of this program?
#
# Option A:
# A
# B
# C
#
# Option B:
# A
#
# Option C:
# C
# B
# A
#
# Option D:
# C
#
# Answer: C (Option C)
# Explanation: Because these are three separate `if` statements (not `elif`), Python checks every condition in top-to-bottom order. `marks = 95` satisfies all three (`>= 60`, `>= 75`, and `>= 90`), so it prints "C", then "B", then "A".

marks = 95
if marks >= 60:
    print("C")
if marks >= 75:
    print("B")
if marks >= 90:
    print("A")