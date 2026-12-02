# S2: Read a three-digit number and print it reversed.
# Sample: 123 gives 321.

num3 = int(input("Enter a three-digit number: "))
d1 = num3 // 100
d2 = (num3 // 10) % 10
d3 = num3 % 10
reversed_num = (d3 * 100) + (d2 * 10) + d1
print(reversed_num)