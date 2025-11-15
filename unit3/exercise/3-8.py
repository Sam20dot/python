# this is exercises is about the organizing the list 
places=["kigali","usa","dubai","nairobi"]

print(places)

# then use sorted to print the list as it is 
print (sorted(places))

print(places)

# then we are going to add the modulations 
places.reverse()
print(places)

# lets make the index error so that we can learn how is being sorverd 
print(places[4])
'''raceback (most recent call last):
  File "/home/sam/python/unit3/exercise/3-8.py", line 16, in <module>
    print(places[4])
          ~~~~~~^^^
IndexError: list index out of range
'''
# this means that the error has happen becouse we have requested the numbers which is beyond what 
# was needed 
