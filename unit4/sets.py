# the sets 
'''
 the set are likely the same as the list or the tuple and the operations are the same 
 syntax :
 set = {value1,value2,value3 ,....}

'''
# example :
Days ={
    "monday", "Tuesday","Wensday","Thursday","Friday","sarturday","sunday"
}

print (Days)
for i in Days :
    print (i)
print (type(Days))
setA={1,2,3,4,4,4,3,2,2,3,6,7,5,4}
setB={2,3,4,3,2,3,4,6,1,1,2,3,5,8,200,6}
print (setA | setB)
print (setA & setB)
print (setB -setA)
# print the symetric difference 
print (setA ^ setB)
sam=(32,45,65,77,32,45,32,45,54)
sam=set(sam)
print (sam)
sam1=list(sam)
print(sam1)
sam2= tuple(sam1)
print (sam2)