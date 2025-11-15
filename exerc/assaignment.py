# we are going to write the codes that will takes 

name= str (input (" hello what is your name :"))
print(f" welcome into our communicty we are very happy to have u {name.upper()}")
students=[]
while True :
  
    action = str(input (" enter the action you want to perform :"))

    if action=='add' :
        student=str(input("enter the name of the student:"))
        students.append(student)
        print(f" thank you for adding new student {student.upper()}")

    elif action=='get' :
        print(f" the students now are {students}")

    elif action=='update' :
        updatedStudent= str(input(" enter the student you want to Update:"))
        for stend in students :
            if stend== updatedStudent:
                index=students.index(stend)
                print (" the student found",updatedStudent)
                newName=str(input (" enter new name :"))
                students[index]=newName
                print (" name has been approved",students )
            elif stend!=updatedStudent :
                print(" student not found ")
    elif action=="delete" :
        deletedName=str(input (" enter the name you want to delete:"))
        for stdent in students :
            if stdent !=deletedName : 
                print (" name you have enterd not found ")
            else :
                index=students.index(stdent) 
                del students[index]
                print (f" the student has deleted succesfully {students}")


