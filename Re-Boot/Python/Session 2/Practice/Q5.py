# Question 5: and, or, not
# What is the output of this program?
#
# Option A:
# False
# True
# False
#
# Option B:
# False
# False
# True
#
# Option C:
# False
# True
# True
#
# Option D:
# True
# True
# True
#
# Answer: C (Option C)
# Explanation: `age >= 18` is True, and `has_id` is False.
# - `True and False` evaluates to `False`
# - `True or False` evaluates to `True`
# - `not False` evaluates to `True`

age = 20
has_id = False
print(age >= 18 and has_id)
print(age >= 18 or has_id)
print(not has_id)