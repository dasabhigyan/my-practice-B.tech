"""
1. Word Capitalization

Problem Statement:
Given a word, capitalize its first letter and leave all other characters 
exactly as they are. If the first letter is already capitalized, the word 
should remain unchanged.

Input Format:
The input contains a single string representing the word.

Output Format:
Print the transformed string where the first letter is uppercased.

Example 1:
Input:
hello
Output:
Hello

Example 2:
Input:
already
Output:
Already

Constraints:
1 <= length of string <= 100
The string contains only English letters (both uppercase and lowercase)
"""

s = input()

print(s[0].upper() + s[1:])