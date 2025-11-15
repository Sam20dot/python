# this is the codes for the list is the
# the list store the informations of the different things which has the different things 
aline_0= {'color':"green",'point':5}
 # we access the informations in the dictornary as we do in the list but we use the key of the names 
 # becosue the we have the key and values 

print(aline_0['color'])
print(aline_0['point'])

# small dictioray is for one keypair 
aline_1= {'color':'green'}


# accessing the informations into the dictionary 
print (aline_1['color'])


# now we can give the player the points according to the aline he or she has shoot 

new_points= aline_0['point']

print (f" you have shoot the aline whose color is {aline_0['color']}\n and you have earned the following points {aline_0['point']} ")

# adding the new values into the codes or the dictionary and we can use 
# let add the postions of the allay 
aline_0["x_position"]=0
aline_0['y_position']=25

# let check if the aline has been addited to it 
print (aline_0)


newAliene={}
newAliene["color"]= "green"

newAliene["points"]=5
newAliene["X_position"]=0
newAliene["Y_position"]=32

# when we print the new aliane we will see that there are the all the key_values pair 
# has been added into it 
print(f" the new aliene that has been fallen must be look like this\n  {newAliene}")



# in the new valies of the new aline we want to change some values that is 
# is not good and we will use the eirster ways 
newAliene['X_position']=1000
# and then lets see if that has been changed 
print (f" the followint the x axis has been changed and now is {newAliene}")




