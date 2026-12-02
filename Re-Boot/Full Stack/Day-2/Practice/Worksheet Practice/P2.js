let userInput = Number(prompt("Enter the Password"))
const passWord = 1234;
if (userInput === passWord) {
    console.log("Welcome, admin!")
}
else{
    console.log("Wrong username or password")
}