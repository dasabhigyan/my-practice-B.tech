n = int(input())

d1 = n % 10        # last digit (ones)
d2 = (n // 10) % 10  # middle digit (tens)
d3 = n // 100      # first digit (hundreds)

rev = d1 * 100 + d2 * 10 + d3
print(rev)
