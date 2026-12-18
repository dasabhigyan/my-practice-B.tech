/*
16. Strict or Loose?

Problem Statement:
In class you saw that JavaScript has two ways to check if values are equal: strict equality (===)
and loose equality (==). They don't always agree, for example 5 === "5" is false but 5 == "5"
is true.

The starter code already reads two values and stores them in variables called a and b for you.
They can be numbers, strings, booleans or null, and they keep their real type (so 5 is a number
and "5" is a string).

Write code below the starter code that compares a and b and prints exactly one of these:
- strictly equal, if a and b are equal using ===
- loosely equal, if they are not equal using ===, but are equal using ==
- not equal, if they are not equal using either

Do not change the starter code. Your output must be exactly one of the three phrases above,
in lowercase.

Input Format:
Two lines:
- Line 1: the value of a
- Line 2: the value of b
Each value is written the way you would write it in JavaScript code:
- numbers are written as they are, for example 5 or 0
- strings are written inside double quotes, for example "5" or "hello"
- booleans are written as true or false
- null is written as null
These are already read into a and b by the starter code, with the correct type.

Output Format:
Print a single line: strictly equal, loosely equal or not equal.

Examples:
Example 1:
Input:
5
5
Output:
strictly equal
Explanation: Both values are the number 5, so a === b is true.

Example 2:
Input:
5
"5"
Output:
loosely equal
Explanation: a is the number 5 and b is the string "5". The types are different, so a === b is
false, but == converts them to the same type first, so a == b is true.

Example 3:
Input:
5
6
Output:
not equal
Explanation: 5 and 6 are different values, so both === and == give false.

Constraints:
- a and b are each a number, a string, true, false or null
- Strings in the input are always written inside double quotes
- The output must be printed using console.log()
*/

const input = require("fs").readFileSync(0, "utf8").trim().split(/\r?\n/);
const a = JSON.parse(input[0]);
const b = JSON.parse(input[1]);
// ----------------------------------------------------------
// Write your code below this line
// Check strict equality first, then loose equality, and finally neither
if (a === b) {
    console.log(`strictly equal`);
} else if (a == b) {
    console.log(`loosely equal`);
} else {
    console.log("not equal");
}