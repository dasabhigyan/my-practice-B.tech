# Question 2: if and else
# What is the output of this program?
#
# Option A:
# Even
#
# Option B:
# True
#
# Option C:
# 1
#
# Option D:
# Odd
#
# Answer: D (Option D)
# Explanation: 7 % 2 evaluates to 1 (remainder when 7 is divided by 2), so n % 2 == 0 is False and the else block runs, printing "Odd".

n = 7
if n % 2 == 0:
    print("Even")
else:
    print("Odd")