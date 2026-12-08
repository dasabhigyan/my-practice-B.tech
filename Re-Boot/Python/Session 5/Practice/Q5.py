"""
Question 5: Reverse

n = 123
rev = 0
while n > 0:
    rev = rev * 10 + n % 10
    n = n // 10
print(rev)

Reverse. Trace the loop by hand (n, n % 10, rev), then choose the output.

What is the output of this program?

Options:
Option A: 6
Option B: 321
Option C: 123
Option D: 3
"""

# --- Code Execution ---
n = 123
rev = 0

while n > 0:
    # Shift existing digits of rev left by multiplying by 10, then add the last digit (n % 10)
    rev = rev * 10 + n % 10
    # Drop the last digit using floor division (// 10)
    n = n // 10

print(rev)

# Iteration 1: n = 123 (> 0) -> n % 10 = 3, rev = 0 * 10 + 3 = 3,    n becomes 12
# Iteration 2: n = 12  (> 0) -> n % 10 = 2, rev = 3 * 10 + 2 = 32,   n becomes 1
# Iteration 3: n = 1   (> 0) -> n % 10 = 1, rev = 32 * 10 + 1 = 321, n becomes 0
# Loop ends because n > 0 is False (0 > 0 is False)
# print(rev) outputs: 321

# --- Final Answer ---
# Correct Option: Option B
# Output:
# 321