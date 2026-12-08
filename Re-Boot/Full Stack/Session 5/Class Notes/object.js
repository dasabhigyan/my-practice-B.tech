let studentDetails = {
    firstName : "Abhigyan",
    roll : 193,
    isSmart : true,
    marks:{
        fsd:5,
        python:4,
        maths:1
    },
    address:{
        houseNum:180,
        pinCode:756001,
        district: "Balasore",
        state : "Odisha"
    }
}



//CRUD
//C = Create
studentDetails["gender"] = "Male"
console.log(studentDetails)
studentDetails.marks["comms"] = 5


//U = update
studentDetails["roll"] = 200
studentDetails.friends = {
    friendOne : "Kabir",
    friendTwo : "Subhranil"
}


//R = Read
console.log(studentDetails.marks)   // this is to read the object
console.log(studentDetails["address"]["pinCode"]) // this is also to read the object


//D = Delete