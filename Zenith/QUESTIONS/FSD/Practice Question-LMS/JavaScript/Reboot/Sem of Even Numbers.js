/*
15. Sum of Even Numbers

Problem Statement:
Complete the function sumOfEvens(nums). It receives an array of whole numbers and
should return the sum of only the even numbers in it.

A number is even if it divides by 2 with nothing left over (for example 4, 0 and -6
are even). If there are no even numbers, return 0.

Input Format:
A single line of integers separated by spaces. The starter code reads them into the
array nums for you.

Output Format:
Return one number: the sum of the even numbers. The starter code prints it.

Examples:
Example 1:
Input:
1 2 3 4 5 6
Output:
12
Explanation: 2 + 4 + 6 = 12

Example 2:
Input:
7 9 11
Output:
0
Explanation: There are no even numbers, so the sum is 0

Constraints:
- 1 <= number of integers <= 1000
- -10^4 <= each integer <= 10^4
- Time limit: 2000 ms
- Memory: 256 MB
*/

// Complete the function below.
function sumOfEvens(nums) {
    // Write your code here
    // Start with a running sum of 0
    let sum = 0;

    // Loop through each element index in nums
    for (let i = 0; i < nums.length; i++) {
        // Check if the element at index i is even
        if (nums[i] % 2 === 0) {
            // Add the even number's value (not its index) to sum
            sum += nums[i];
        }
    }

    // Return the final sum
    return sum;
}

// ------------------------------------------------------------
// Do not edit below this line. It reads the input and prints your answer.
// ------------------------------------------------------------
const input = require('fs').readFileSync(0, 'utf8').trim();
const nums = input.split(/\s+/).map(Number);
console.log(sumOfEvens(nums));