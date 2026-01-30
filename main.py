import random
'''
1 for snake
-1 for water
0 for gun

'''
print("""
SNAKE - WATER - GUN GAME
------------------------
Rules:
- Snake drinks Water  => Snake wins
- Water drowns Gun    => Water wins
- Gun kills Snake     => Gun wins

Choices:
Snake = s
Water = w
Gun   = g
------------------------
Enter your choice (S / W / G):
""")

computer=random.choice([-1,0,1])
youstr=input("Enter your choice: ")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1: "snake", -1: "water", 0: "gun"}

you = youDict[youstr]

# by now we have 2 variables you and computer

print(f"you chose {reverseDict[you]}\ncomputer chose {reverseDict[computer]}")

if(computer == you):
    print("Its a  Draw")

else:
    if(computer ==-1 and you ==1):
        print("You Win!")  

    elif(computer ==-1 and you ==0):
        print("You Lose!")    

    elif(computer ==1 and you ==-1):
        print("You Lose!")  

    elif(computer ==1 and you ==0):
        print("You Win!")        

    elif(computer ==0 and you ==1):
        print("You Lose!")  

    elif(computer ==0 and you ==-1):
        print("You Win!")    

    else:
        print("Some thing wrong")    


   