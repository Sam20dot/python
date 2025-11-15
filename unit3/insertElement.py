# here we are going to insert the elements using the names and the insert and 
# their indecies 
'''
 this has the syntax which is 
 syntax:
     listname.insert(index of the items to go , the actual things or values)
      the following is the examples which defines them as it is 
'''
motocycles=[]
motocycles.insert(0," this is the first one ")

print(motocycles)
motocycles.insert(1," this is the codes ")
print(motocycles)

# let test if someone put this at the distance which is not established here in this plaves 
print (motocycles.insert(4," this is test for seeing if the codes can be there "))
# None 
# that means we can not jump the index for adding the numbers using inserts 

'''
 the intersting things here is that this function or methods it moves the items 
 this operator shifts every other values in the list of the postion of the right 
 as the next examples hows 
'''
school= [" engilish","mathematics","people"]

school.insert(2," that was the codes time ")

print (school)
# the works word iw ant to find the we will see that that function 
# and it will pusn the differejntand then we can 

#[' engilish', 'mathematics', ' that was the codes time ', 'people']
engineering= school.insert(0," engineering ")
engineering=school.append(" electronic and telecomunication")
print (school)