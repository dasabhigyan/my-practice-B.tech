row = int(input())
cols = int(input())
num = 1
i = 1
while i <= row:
    j = 1
    while j <= cols:
        if j > 1:
            print(" ", end = "")
        print(num, end = "")
        num += 1
        j += 1
    print()
    i += 1


