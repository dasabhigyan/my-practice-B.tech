# Question 15: Power without **
base = int(input())
power = int(input())
i = 1
result = 1
while i <= power:
    result = result * base
    i += 1
print(result)