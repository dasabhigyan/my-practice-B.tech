let orderValue = Number(prompt("Enter the order value:"))
if (orderValue >= 500) {
    console.log("Delivery: Rs. 0")
}
else if(orderValue >= 200 && orderValue <= 499){
    console.log("Delivery: Rs. 30")
}
else if(orderValue <= 200){
    console.log("Delivery: Rs. 50")
}
