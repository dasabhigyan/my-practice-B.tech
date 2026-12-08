function printTriangle(obj, times){
    let i = 1
    while(i<=times) {
        console.log(obj.repeat(i))
        i++
    }
}
printTriangle("*",4)