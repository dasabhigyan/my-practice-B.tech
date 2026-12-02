# S1: Read a three-digit number and print the sum of its digits.
# Sample: 472 gives 13.

num3 = int(input("Enter a three-digit number: "))
d1 = num3 // 100
d2 = (num3 // 10) % 10
d3 = num3 % 10
print(d1 + d2 + d3)