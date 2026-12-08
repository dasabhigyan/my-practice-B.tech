/*
14. Find the Largest Number

Problem Statement:
Complete the function findLargest(nums). It receives an array of integers and
should return the largest number in it.
The array can contain negative numbers. It can even contain only negative numbers.

Input Format:
A single line of integers separated by spaces. The starter code reads them into the
array nums.

Output Format:
Return one number: the largest value in the array.

Examples:
Example 1:
Input:
3 8 1 9 4
Output:
9
Explanation: 9 is bigger than every other number

Example 2:
Input:
-5 -2 -9
Output:
-2
Explanation: Every number is negative, and -2 is the largest of them

Constraints:
- 1 <= number of integers <= 1000
- -10^6 <= each integer <= 10^6
- Time limit: 2000 ms
- Memory: 256 MB
*/

// Complete the function below.
function findLargest(nums) {
    // Write your code here
    // Start with the first element as the largest seen so far (works for negative numbers too)
    let big = nums[0];

    // Check every remaining element in nums
    for (let i = 0; i < nums.length; i++) {
        // Update big if the current element is strictly greater
        if (nums[i] > big) {
            big = nums[i];
        }
    }

    // Return the largest number found
    return big;
}

// ------------------------------------------------------------
// Do not edit below this line. It reads the input and prints your answer.
// ------------------------------------------------------------
const input = require('fs').readFileSync(0, 'utf8').trim();
const nums = input.split(/\s+/).map(Number);
console.log(findLargest(nums));