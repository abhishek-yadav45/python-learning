'''
1 for Rock        
-1 for Paper                
 0 for Scissors              
'''

import random

# Computer choice
computer = random.choice([-1,0,1])

# User choice 
youstr = input("Enter your choice (r/p/s): ").lower()

youDict = {"r" :1, "p":-1 , "s": 0}
reverseDict = {1 : "Rock", -1 :"Paper", 0 : "Scissors"}

if youstr not in youDict:
    print("Invalid choice! Please enter r, p, or s.")
    exit()

you = youDict[youstr]

# Display choices

print(f"You chose : {reverseDict[you]}")
print(f"Computer chose : {reverseDict[computer]}")

# Decide winner
if (computer == you):
  print("It's a Draw!")

elif((computer - you)== -1 or (computer - you)== 2 ):
  print("You Win! ")

else:
  print("You Lose! ")

