let digit = 472;
let sum = 0;
while (digit > 0) {
    let num = digit % 10;
    sum += num;
    digit = Math.floor(digit/10);
}
console.log(`Sum of digits: ${sum}`)