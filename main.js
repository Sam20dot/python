// this is the high order function we are going to make the systeme 

function add(database) {
    let name= prompt(" enter the name of the user ")
    let school= prompt(" enter the school he or she study :")
    let disctrict= prompt(" enter the disctrict :")
    let student= {name:name,school:school, disctrict:disctrict}
    database.push(student)
    return database

    

}
students=[]
add(students)
console.log(students)
