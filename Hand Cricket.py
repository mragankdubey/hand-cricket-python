#-------Hand Cricket Game-------


import random
line = "~"*32
line2 = "*"*32


#Your Batting 
print(line)
print("Batting First")
total1 = 0
while True:
	bat1 = int(input(f"{line2}\nChoose a number from 1-6: "))
	ball1 = random.randint(1,6) 
	if bat1 == ball1:
		print(line)
		print("You're Out !")
		print(line)
		break
	total1+= bat1
	print("Your Score:",total1)
		
		
#Your Balling 
print(line)
print("Time to ball")
total2=0
while True:
	bat2 = random.randint(1,6)
	ball2 = int(input(f"{line2}\nChoose a number from 1-6: "))
	print("Computer Score:",total2)
	if bat2 == ball2:
		print(line)
		print("Wicket !")
		print("You won")
		print(line)
		exit()
	total2+= bat2
	
	if total2>total1:
		print("Run chased, You Lost")
		exit()