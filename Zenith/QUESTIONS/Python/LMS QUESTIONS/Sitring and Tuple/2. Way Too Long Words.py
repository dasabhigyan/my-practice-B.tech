"""
2. Way Too Long Words

Problem Statement:
A word is considered "too long" if its length is strictly greater than 10 characters.
If a word is too long, you must replace it with a special abbreviation. The 
abbreviation is formed by keeping the first letter, appending the number of 
characters omitted from the middle, and then appending the last letter.
If a word is 10 characters or shorter, it is not abbreviated and should be left 
exactly as it is.

Input Format:
The first line contains a single integer n, representing the number of words.
The following n lines each contain a single string representing a word.

Output Format:
Print exactly n lines. For each word, print its abbreviation if it is too long; 
otherwise, print the word unchanged.

Example 1:
Input:
4
word
localization
internationale
z

Output:
word
l10n
i12e
z

Explanation:
- "word" is 4 characters (<= 10), so it remains unchanged.
- "localization" is 12 characters (> 10). It begins with 'l', ends with 'n', and 
  has 10 letters in between, so it becomes "l10n".
- "internationale" is 14 characters (> 10). It begins with 'i', ends with 'e', and 
  has 12 letters in between, so it becomes "i12e".
- "z" is 1 character, so it remains unchanged.

Constraints:
1 <= n <= 100
1 <= length of each word <= 100
Each word consists only of lowercase English letters
"""

n = int(input())

for _ in range(n):
    w = input()
    if len(w) > 10:
        print(f"{w[0]}{len(w) - 2}{w[-1]}")
    else:
        print(w)