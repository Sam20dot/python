#this is the when we want to copy the codes we start with listing the list 
# we will use and then we slice it but on the first and the last 
# index we put nothings 
my_food=['chips','tomatoes',"pizza","banana"]

# my friend also like it so 
friend_food=my_food[:]
print(f" this is the food slice which has been cut and display them here  {friend_food}")

# to prove that this lists are different we can add food type in every parts and test how they are behaving 
my_food.append("carrot")

friend_food.append("sousins")

# let start and check what is inside 
print(" my fouvarite food is \n") 
print(my_food)

print(" the friend food ")
print(friend_food)