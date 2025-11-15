# here is the example of the list from the bools 
student=["sam","poul","kevin","peoople"]

print (student)
# to acess the value or the items within the list we use the index 
'''
 the index of the value in the list all the items has the values and has index 
 syntax: 
    name of the list followed by index of the things within the list and for which is inclosed withi
    in the blacket 
    example:
    student[0];
'''
# here we are going to make the codes that will print the user according the index where he or she he is 
index = int (input (" enter the index of the student below 4 :"))

if index<4 :
    # we can use the methods like the title for making the name to be the best and well represenatble 
 
    print(f" the student who is on {index} he is name is {student[index].title()}")
else :
    print(" the index user entered is out of the range ")
'''
 REVASLE LISTING AND LIST ELEMENTS ACCESSING 
  here we start from negative one index that part we list the elements from the last to the first 
  syntax: name of the list followed by [- with minus number ]
  example: as listed bellow 
'''
num=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,19]

#then we are going to access the informations from the last numbers 
print(num[-1])

'''
 the results are :
  the index user entered is out of the range 
19
'''
print(num[-3])
print(num[-4])


# we can build the messages using the list elements by using the fstring 
bicycles = ['trek', 'cannondale', 'redline', 'specialized']
message=f" the fist bicycles i have bought was {bicycles[2].title()}"

print(message)

# the answers here is the fist bicycles i have bought was Redline 
# now we will continue at 8:30 in the class let now focus on the electrical machine 



