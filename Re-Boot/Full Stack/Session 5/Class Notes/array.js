let rebootStudentsRollNumber = [1,2,3,4,5,6,7,8,9];
let rebootStudentName = ["Abhigyan","Kabir","Vanshika"]

// CURD
let lengthOfArray = rebootStudentsRollNumber.length;
console.log(lengthOfArray)
console.log(rebootStudentName[1])
console.log(typeof NaN)



let i = 0;
while(i<rebootStudentName.length){
    if(rebootStudentName[i] == "Kabir") {
        console.log(`Its is present at index ${i}`)
    }
    i++;
}