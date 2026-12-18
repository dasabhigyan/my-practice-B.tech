// 12. Sum of Digits
//
// Problem Statement:
// Complete the function digitSum(n). It receives a non-negative whole
// number and should return the sum of its digits.
// For example, the digits of 472 are 4, 7 and 2, so the answer is 13.
//
// Input Format:
// A single non-negative integer. The starter code passes it in as the number n.
//
// Output Format:
// Return one number: the sum of the digits of n.
//
// Examples:
// Example 1:
//   Input: 472
//   Output: 13
//   Explanation: 4 + 7 + 2 = 13
//
// Example 2:
//   Input: 0
//   Output: 0
//   Explanation: 0 has a single digit, 0
//
// Constraints:
// 0 <= n <= 10^9 | Time limit: 2000 ms | Memory: 256 MB

// Complete the function below.
function digitSum(n) {
  // Write your code here
  let total = 0;
  while (n > 0) {
    let lastDigit = n % 10;
    total += lastDigit;
    n = Math.floor(n / 10);
  }
  return total;
}

// ------------------------------------------------------------
// Do not edit below this line. It reads the input and prints your answer.
// ------------------------------------------------------------
const input = require('fs').readFileSync(0, 'utf8').trim();
console.log(digitSum(Number(input)));