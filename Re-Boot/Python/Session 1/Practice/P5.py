# P5: Read a temperature in Celsius. Print it in Fahrenheit (C * 9 / 5 + 32).
# Sample Input: 40
# Expected Output: 104.0

c = int(input("Enter temperature in Celsius: "))
f = (c * 9 / 5) + 32
print(f)