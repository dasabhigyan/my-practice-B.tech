num = Number(prompt("Enter the Number"));
let i = 2
let count = 1 
while (i <= num){
    if (num % i === 0){
        count++;
    }
    i++
}
if (count === 2){
    console.log("Number is prime")
}
else {
    console.log("Number is not prime")
}