# to invite people to dneer and the exercise says that we have 
# almost to invite the three poeple let do it 
guest_list=['patient',"sostene","yves"]
for guest in guest_list :
    print (f" hello {guest.title()} today i wanted to invite you to join me to dinner please")
    # oook yves is not there we are going to replace him with Rocket
print(" the student who can not attend the dinner is:  ")
print(guest_list[2])

del guest_list[2]
new_guest= guest_list.insert(2,"Rocket")
print(guest_list)

print( " hello my people i have seen new table you can join me ")
newP=['jolie','kevin','uwakane']
for new in newP :
    guest_list.append(new)
    print(f" hello {new.title()} i am so excited to invite you to join me on dinner today")

# 3-7 activity 
# becouse the table i have espect to reach on me is not going to reach on me 
# on time that why i will find the best way to make it better and let them know before they cames 
print(" hello poeple i have lost all the teable i espected to have ")

print (guest_list)
for peop in guest_list :
    index=0
    if index<=2 :

     removed=guest_list.pop(index)
     print(f" you have removed from the list {removed} due to we dont have enough desic where you can sit ")
     index+=1
     print (guest_list)

   
