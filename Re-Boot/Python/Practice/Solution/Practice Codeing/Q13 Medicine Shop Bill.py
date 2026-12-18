num = int(input())
price = list(map(int, input().split()))
expensive = []
sasta = 0
total = 0
for i in range(num):
    if price(i) > 100:
        expensive.append(price(i))
    if price(i) <= 50:
        sasta += 1
    total += price(i)
if total > 1000:
    grandTotal = total*0.9
else:
    grandTotal = total
print(*expensive)
print(sasta)
print(total)
print(f"{grandTotal:.2f}")