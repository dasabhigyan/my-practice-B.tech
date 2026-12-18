/*
18. Even or Odd?

Problem Statement:
A number is even if it can be divided by 2 with nothing left over (like 4, 10 or 0),
and odd if there is something left over (like 7 or 15).

The starter code already reads a whole number and stores it in a variable called n for you.
Write code below the starter code that prints true if n is even and false if n is odd.

Do not change the starter code. Your output must be exactly true or false, in lowercase.

Input Format:
One line containing a whole number n.
This is already read into n (as a number) by the starter code.

Output Format:
Print a single line: true if n is even, or false if n is odd.

Examples:
Example 1:
Input:
4
Output:
true
Explanation: 4 divided by 2 is 2 with nothing left over, so 4 is even.

Example 2:
Input:
7
Output:
false
Explanation: 7 divided by 2 is 3 with 1 left over, so 7 is odd.

Example 3:
Input:
0
Output:
true
Explanation: 0 divided by 2 is 0 with nothing left over, so 0 is even.

Constraints:
- n is a whole number, 0 <= n <= 1,000,000
- The output must be printed using console.log()
*/

const input = require("fs").readFileSync(0, "utf8").trim().split(/\r?\n/);
const n = Number(input[0]);
// ---------------------------------------------------------
// Write your code below this line
// Check remainder when divided by 2 using the modulo (%) operator
if (n % 2 === 0) {
    console.log("true");
} else {
    console.log("false");
}