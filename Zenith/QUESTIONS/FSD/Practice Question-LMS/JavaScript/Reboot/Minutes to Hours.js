/*
17. Minutes to Hours

Problem Statement:
A video-learning platform stores how long each student has watched in minutes.
On the student dashboard, this needs to be shown in hours and minutes instead,
because "125 min" is harder to read than "2 hr 5 min".

The starter code already reads the total watch time and stores it in a variable
called totalMinutes for you.

Write code below the starter code that splits totalMinutes into full hours and
the minutes left over, and prints them in this exact format:
<hours> hr <minutes> min

There are 60 minutes in an hour. The hours must be a whole number (no decimals),
and the left-over minutes will always be between 0 and 59.
You will need Math.floor(), which removes the decimal part of a number.
For example, Math.floor(7.9) gives 7 and Math.floor(2.08) gives 2.

Do not change the starter code. Your output must match the format
exactly, including the spaces.

Input Format:
One line containing a whole number: the total watch time in minutes.
This is already read into totalMinutes (as a number) by the starter code.

Output Format:
Print a single line in the format:
<hours> hr <minutes> min

Examples:
Example 1:
Input:
125
Output:
2 hr 5 min
Explanation: 125 minutes contains 2 full hours (120 minutes), with 5 minutes left over.

Example 2:
Input:
60
Output:
1 hr 0 min
Explanation: 60 minutes is exactly 1 hour, so 0 minutes are left over. The 0 min must still be printed.

Example 3:
Input:
45
Output:
0 hr 45 min
Explanation: 45 minutes is less than one hour, so there are 0 full hours. The 0 hr must still be printed.

Constraints:
- totalMinutes is a whole number, 0 <= totalMinutes <= 10,000
- The output must be printed using console.log()
*/

const input = require("fs").readFileSync(0, "utf8").trim().split(/\r?\n/);
const totalMinutes = Number(input[0]);
// ---------------------------------------------------------
// Write your code below this line
// Divide by 60 and floor to get whole hours; use modulo 60 for remaining minutes
let hour = Math.floor(totalMinutes / 60);
let min = totalMinutes % 60;
console.log(`${hour} hr ${min} min`);