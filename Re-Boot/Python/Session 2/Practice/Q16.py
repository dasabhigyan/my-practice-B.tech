# Question 16: Ticket price by age
# Read an age. Print the ticket price: below 5 is 0, 5 to 17 is 100, 18 to 59 is 200, 60 or more is 120.
#
# Input:
# One whole number: the age.
# Read each value with input() and do not print any prompt text.
#
# Output:
# One line: the ticket price.
#
# Example:
# Input:
# 65
# Output:
# 120

age = int(input())

if age < 5:
    print(0)
elif age <= 17:
    print(100)
elif age <= 59:
    print(200)
else:
    print(120)