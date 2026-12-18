/*
===============================================================================
Problem: 8. Palindrome Number
===============================================================================
A number is a palindrome if it reads the same forwards and backwards.
For example, 121 and 4884 are palindromes, but 123 is not.

Complete the function isPalindrome(n). It should return true if n is a
palindrome and false otherwise.
Solve it with maths on the number only, without turning it into a string.

Input Format:
A single non-negative integer. The starter code passes it in as the number n.

Output Format:
Return true or false.

Examples:
- Input: 121  -> Output: true  (Reversed, 121 is still 121)
- Input: 123  -> Output: false (Reversed, 123 becomes 321, which is different)

Constraints:
0 <= n <= 10^9 | Time limit: 2000 ms | Memory: 256 MB

Explanation:
1. Save the original number (original = n) before modifying n.
2. Start rev = 0.
3. While n > 0:
   - Take the last digit using n % 10.
   - Shift rev left by multiplying by 10 and add lastDigit.
   - Shrink n by removing the last digit using Math.floor(n / 10).
4. Return true if original === rev, otherwise false.
===============================================================================
*/

function isPalindrome(n) {
  let original = n;
  let rev = 0;

  while (n > 0) {
    let lastDigit = n % 10;
    rev = rev * 10 + lastDigit;
    n = Math.floor(n / 10);
  }

  if (original === rev) {
    return true;
  } else {
    return false;
  }
}

// Do not edit below this line. It reads the input and prints your answer.
const input = require('fs').readFileSync(0, 'utf8').trim();
console.log(isPalindrome(Number(input)));