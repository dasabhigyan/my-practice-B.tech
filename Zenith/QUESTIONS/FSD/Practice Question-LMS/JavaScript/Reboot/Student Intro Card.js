/*
19. Student Intro Card

Problem Statement:
Your college is printing intro cards for new students. Each card has one line
that says the student's name, their city, and how old they will be next year.

The starter code already reads the student's details and stores them in three
variables for you:
- name — the student's name
- city — the city they are from
- age — their current age (already converted to a number)

Write code below the starter code that prints the intro line in this exact format:
Hi, I am <name> from <city>. Next year I will be <age + 1>.

Do not change the starter code. Your output must match the format
exact, including spaces and the full stop at the end.

Input Format:
Three lines:
- Line 1: the student's name (a string)
- Line 2: the student's city (a string, may contain spaces)
- Line 3: the student's current age (a whole number)
These are already read into name, city and age by the starter code.

Output Format:
Print a single line:
Hi, I am <name> from <city>. Next year I will be <age + 1>.

Examples:
Example 1:
Input:
Riya
Delhi
19
Output:
Hi, I am Riya from Delhi. Next year I will be 20.
Explanation: Riya is 19 now, so next year she will be 19 + 1 = 20.

Example 2:
Input:
Kabir
Pune
18
Output:
Hi, I am Kabir from Pune. Next year I will be 19.

Constraints:
- name and city are non-empty strings
- city may contain spaces (for example, New Delhi)
- age is a whole number, 1 <= age <= 100
- The output must be printed using console.log()
*/

// ---- Do not change this part: it reads the input for you ----
const input = require("fs").readFileSync(0, "utf8").trim().split(/\r?\n/);
const name = input[0].trim();
const city = input[1].trim();
const age = Number(input[2]);
// -------------------------------------------------------------

// Write your code below this line
// Use a template literal to insert name, city, and age + 1 into the exact sentence format
console.log(`Hi, I am ${name} from ${city}. Next year I will be ${age + 1}.`);