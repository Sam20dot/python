# this is the exercises and how they are working 
# to count from one to 20 
for num in range(1,21) :
    print(num)

# task 2 to print from one million to one 
# for reserving the time for not using it but it actually works 

'''for million in range(1,1000000) :
    print(" this is the codes for millions")
    print(million)
    '''
# to list the list bewteen the one and 21 but which is odd 
odd_number=list(range(1,21,2))
print(odd_number)

# by using list comprehesion 
mulitpe=[three*3 for three in range(1,31)]
print (mulitpe)

# and when we say that we need to make the codes better than that 
# and we are going to make the cube 
for cube in range(1,10) :
    cube**2 
    print (cube)

# then we add the last thinngs for what we call list comprehension 
cubes=[numbs**3 for numbs in range(1,10)]
print(cubes)
# i can make the cube to become list 
c=list (range(2,43))