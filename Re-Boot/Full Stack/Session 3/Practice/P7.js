function printLarger(a, b){
    if (a === b){
        console.log(`Both are equal`)
    }
    else if (a > b){
        console.log(`Larger: ${a}`)
    }
    else {
        console.log(`Larger: ${b}`)
    }
}

printLarger(12, 19)
printLarger(7, 7)
