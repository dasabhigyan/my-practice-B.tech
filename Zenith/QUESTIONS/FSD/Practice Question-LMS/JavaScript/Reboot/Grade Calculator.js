// 11. Grade Calculator
//
// Problem Statement:
// Complete the function getGrade(marks). It receives a student's marks
// out of 100 and should return their letter grade using this table:
//   90 to 100 -> A
//   80 to 89  -> B
//   70 to 79  -> C
//   60 to 69  -> D
//   below 60  -> F
//
// Input Format:
// A single integer. The starter code passes it in as the number marks.
//
// Output Format:
// Return one of the strings "A", "B", "C", "D" or "F".
//
// Examples:
// Example 1:
//   Input: 95
//   Output: A
//   Explanation: 95 is between 90 and 100
//
// Example 2:
//   Input: 89
//   Output: B
//   Explanation: 89 falls just short of 90, so it is a B
//
// Constraints:
// 0 <= marks <= 100 | Time limit: 2000 ms | Memory: 256 MB

// Complete the function below.
function getGrade(marks) {
  // Write your code here
  grade = "A"
  if (marks >= 90 && marks <= 100) {
    grade = "A"
  }
  else if (marks >= 80 && marks <= 89) {
    grade = "B"
  }
  else if (marks >= 70 && marks <= 79) {
    grade = "C"
  }
  else if (marks >= 60 && marks <= 69) {
    grade = "D"
  }
  else if (marks < 60) {
    grade = "F"
  }
  return grade
}

// ------------------------------------------------------------
// Do not edit below this line. It reads the input and prints your answer.
// ------------------------------------------------------------
const input = require('fs').readFileSync(0, 'utf8').trim();
console.log(getGrade(Number(input)));