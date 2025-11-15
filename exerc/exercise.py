fruit= ["mangoes","orange","banana","apple ","strowbelly"]
print(fruit )

# operations 
# each one #######
print (fruit[0])
print(fruit[1])
print(fruit [2])
print(fruit [3])
print(fruit[4])

# to writes the phrase for each fruit 
print (f" this fruit whose name is {fruit[0]} is derecius ")

# to modifying the lists 
fruit[2]="cassava"
print (fruit)

# inserting the new things within the lits 
# append(), sort(index,value )
numb=[]
numb.append(1)
numb.append(2)
numb.append(3)
numb.append(4)
print(numb)
numb.insert(2,1000)
print(numb)

# we are going to start on delete 
del numb[0]
print(numb)

# pop is the function or methods which is used to remove the items and use it for any 
# place 
poped=numb.pop()
print (numb)
print(poped)
print (poped**4)
numb.append(poped)
print (numb)

removed=numb.remove(1000)
print(numb)
print (removed)

# sorting the list and we have seen that we use the sorting by the different things 
subject=["math", "pysics","chemistry","history"]
print (subject)
subject.sort()
print (subject)   
sorter=sorted(subject,reverse=True)
print (sorter)


