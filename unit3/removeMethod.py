# then here we are going to use the remove method 
'''
 THE BEST BEHAVIOR OF THIS REMOVE FROM DEL AND POP
  remove methods: is the method which is used to remove the items by 
  its value or its names where we specify its name and it alread deleted 
  so that why i best than using del becouse 
  del uses the objects index but just in case we dont know where the objects is 
  it can be frustrating that why to use remove method is good way to manage the and to 
  delete the things from the list 
  syntax:
  Listname.remove("the name of the objects to be removed ")
'''
device=["arduino","keypad","saterite","food"]


for dev in device :
    if dev=="food" :
        device.remove(dev)
        print(f" the objects has been removed {dev}")
        print (f" the remaining is {device}")

# by using this methods it shows how the remove works like pro
'''
this output 
 the objects has been removed food
 the remaining is ['arduino', 'keypad', 'saterite']
'''

#NOTE 
'''
.remove() methods is delete one value or one occuarency
 for the best way to use it we use the looping so that it can be 

 the best for making it best for making shure all the things wanted to be removed has 
 ben done as it was planned 
'''