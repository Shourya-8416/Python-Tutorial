'''
Docstring for Python tutorial.Projets.snake_water_game
1 for Sanke
-1 for Water
0 for Gun
'''
import random

def gameWin(comp, you):
    if comp == you:
        return None
    elif comp == 1 and you == 0:
        return False
    elif comp == 0 and you == -1:
        return False
    elif comp == -1 and you == 1:
        return False
    else:
        return True

comp = random.choice([0, 1, -1])  
you = int(input("Choose: Snake(1) Water(-1) Gun(0)\n"))
a = gameWin(comp, you)

print(f"Computer chose {comp}, you chose {you}.")

if a == None:
    print("The game is a tie!")
elif a:
    print("You win!")
else:    
    print("You lose!")

