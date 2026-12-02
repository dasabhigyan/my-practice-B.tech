let order = Number(prompt())
if (order > 500){
    console.log(`Free delivery`)
}
else{
    console.log(`Add Rs. ${500 - order} more for free delivery`)
}