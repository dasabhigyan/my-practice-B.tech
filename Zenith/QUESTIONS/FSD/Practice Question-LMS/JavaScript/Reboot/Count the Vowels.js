/*
13. Count the Vowels

Problem Statement:
Complete the function countVowels(text). It receives a line of text and should
return how many vowels it contains.

The vowels are a, e, i, o, u. Count both lowercase and uppercase vowels (A counts
the same as a). Spaces and other letters are not counted.

Input Format:
A single line of text made of English letters and spaces. The starter code passes it
in as the string text.

Output Format:
Return one number: how many vowels are in the text.

Examples:
Example 1:
Input:
hello world
Output:
3
Explanation: e, o and o are vowels, so the count is 3

Example 2:
Input:
Programming Is Fun
Output:
5
Explanation: o, a, i, I and u are vowels

Constraints:
- 1 <= length of text <= 1000
- The text contains only English letters (a-z, A-Z) and spaces
- Time limit: 2000 ms
- Memory: 256 MB
*/

// Write your reference solution here
// Complete the function below.
function countVowels(text) {
    // Write your code here
    // Initialize vowel counter
    let snt = 0;

    // Loop through every character in text
    for (i = 0; i < text.length; i++) {
        // Check if current character matches any lowercase or uppercase vowel
        if (text[i] === "a" || text[i] === "e" || text[i] === "i" ||
            text[i] === "o" || text[i] === "u" || text[i] === "A" || text[i] === "E" || text
            [i] === "I" || text[i] === "O" || text[i] === "U") {
            snt += 1
        }
    }

    // Return the total vowel count
    return snt
}

// ------------------------------------------------------------
// Do not edit below this line. It reads the input and prints your answer.
// ------------------------------------------------------------
const input = require('fs').readFileSync(0, 'utf8').trim();
console.log(countVowels(input));