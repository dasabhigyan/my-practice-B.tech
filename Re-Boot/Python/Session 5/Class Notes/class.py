n = 246
t = 0
while n > 0:
    t = t + (n % 10) * 2
    n = n // 10
print(t)