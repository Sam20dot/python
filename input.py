# we are going to writes the function which add the poeple 
# this will takes the codes from the and it will add the students in the database 

def addPeople(database) :
    name=input (" enter the person name :")
    school=input ("enter the school he study in :")
    marks= input (" enter the marks he had ")
    district=input (" enter the disctrict :")
    data= {"name":name, "school":school,"marks":marks, "district":district}
    return database.append(data)

def sortByDistrict(database) :
    disctrict= input(" sort By disctrict :")

    sameD=[]
    for datas in database :
        if datas["district"]==disctrict :
            sameD.append(datas)
    return sameD 
def sortByname(database) :
    names=[]
    name= input (" enter the name you want to query with :")
    for datas in database :
        if datas["name"]==name :
            names.append(datas)
    return names
        
        
        
students=[]
while True :
    action= input (" enter the action you want to do :")
    if action=="add" :
      addPeople(students)
      print(f" the students are the following",students)
    elif action=="sort" :
       choice=input (" you want to query by name or district :")
       if choice=="district" :
           
         choosen= sortByDistrict(students)
         print(choosen)
       elif choice=="name" :
           name=sortByname(students)
           print (name)
           



