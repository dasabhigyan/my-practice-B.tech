function printPay(price, qty, isMember = false) {
    let total = price*qty
    if (isMember){
        total = 0.9*total
    }
    console.log(`Pay rs. ${total}`)
};
printPay(100, 3)
printPay(100, 3, true)
