"""
Question 2: Digits come out from the right

n = 472
while n > 0:
    print(n % 10)
    n = n // 10

What is the output of this program?
Each option below is the complete output, line by line.

Option A:
2
7
4

Option B:
4
7
2

Option C:
472
47
4

Option D:
2
7
4
0
"""

# --- Code Execution ---
n = 472

while n > 0:
    # Extract and print the rightmost digit using modulus (%)
    print(n % 10)
    # Remove the rightmost digit using floor division (//)
    n = n // 10

# Iteration 1: n = 472 (> 0) -> prints 2, n becomes 47
# Iteration 2: n = 47  (> 0) -> prints 7, n becomes 4
# Iteration 3: n = 4   (> 0) -> prints 4, n becomes 0
# Loop ends because n > 0 is False (0 > 0 is False)

# --- Final Answer ---
# Correct Option: Option A
# Output:
# 2
# 7
# 4