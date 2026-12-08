let number = 472;
let total = 0;
while (number > 0){
    let n = number%10
    total += n
    number = Math.floor(number/10)   
}
console.log(total)