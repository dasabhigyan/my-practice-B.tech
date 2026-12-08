// 10. Student ID Card
//
// Problem Statement:
// Complete the function createStudent(name, age, city). It should create and
// return an object that describes the student, with these four keys:
//   - name: the student's name
//   - age: the student's age (a number)
//   - city: the student's city
//   - isAdult: true if age is 18 or more, otherwise false
// The starter code prints the object's values in the form
// name | age | city | isAdult .
//
// Input Format:
// A single line: name age city . Name and city are single words, and age is
// an integer. The starter code passes them to your function.
//
// Output Format:
// Return the student object. The starter code prints name | age | city | isAdult .
//
// Examples:
// Example 1:
//   Input: Asha 19 Pune
//   Output: Asha | 19 | Pune | true
//   Explanation: Asha is 19, which is 18 or more, so isAdult is true
//
// Example 2:
//   Input: Kabir 12 Delhi
//   Output: Kabir | 12 | Delhi | false
//   Explanation: Kabir is 12, which is under 18, so isAdult is false
//
// Constraints:
// 1 <= age <= 100 | name and city are single words of English letters
// Time limit: 2000 ms | Memory: 256 MB

// Complete the function below.
function createStudent(name, age, city) {
  // Write your code here
  let isAdult = false;
  if (age >= 18) {
    isAdult = true;
  }
  return {
    name: name,
    age: age,
    city: city,
    isAdult: isAdult
  };
}

// ------------------------------------------------------------
// Do not edit below this line. It reads the input and prints your answer.
// ------------------------------------------------------------
const input = require('fs').readFileSync(0, 'utf8').trim();
const parts = input.split(/\s+/);
const s = createStudent(parts[0], Number(parts[1]), parts[2]);
console.log(s.name + ' | ' + s.age + ' | ' + s.city + ' | ' + s.isAdult);