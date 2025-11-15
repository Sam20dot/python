
players=['charles',"martina","michael","florence","elina"]
print(players[:4])
# that start from zero and print four charter 

print(players[2:])
print(players[-3:])

# looping into the sliced part of the array 
print(" the player within my team and here we are going to writes the first team ")
for player in players[:3] :
    print(f" here is{player.title()} he is good player  ")
