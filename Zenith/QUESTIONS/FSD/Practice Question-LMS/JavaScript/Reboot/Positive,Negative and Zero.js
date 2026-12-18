// 9. Positive, Negative and Zero
//
// Problem Statement:
// Complete the function countSigns(nums). It receives an array of integers
// and should return an object with three keys:
//   - positive: how many numbers are greater than 0
//   - negative: how many numbers are less than 0
//   - zero: how many numbers are exactly 0
// The starter code prints the three values in the order positive, negative, zero.
//
// Input Format:
// A single line of integers separated by spaces. The starter code reads them
// into the array nums.
//
// Output Format:
// Return the object { positive, negative, zero }. The starter code prints its
// three values separated by spaces.
//
// Examples:
// Example 1:
//   Input: 3 -1 0 5 -7 0
//   Output: 2 2 2
//   Explanation: 3 and 5 are positive, -1 and -7 are negative, and there are two zeros
//
// Example 2:
//   Input: 4 4 4
//   Output: 3 0 0
//   Explanation: All three numbers are positive
//
// Constraints:
// 1 <= number of integers <= 1000 | -10^4 <= each integer <= 10^4
// Time limit: 2000 ms | Memory: 256 MB

// Complete the function below.
function countSigns(nums) {
  // Write your code here
  let positive = 0;
  let negative = 0;
  let zero = 0;

  for (let i = 0; i < nums.length; i++) {
    if (nums[i] > 0) {
      positive++;
    } else if (nums[i] === 0) {
      zero++;
    } else {
      negative++;
    }
  }

  return {
    positive: positive,
    negative: negative,
    zero: zero
  };
}