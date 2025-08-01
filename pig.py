import random

def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)
    return roll


while True:
    players= input("Enter the number of players (2-4): ")
    if players.isdigit():
        players=int(players)
        if 2 <= players <= 4:
            break
        else:
           print("Only 2-4 players")
    else:
       print("Invalid, try again")

max_score=60
players_score=[0 for _ in range(players)]

current_score=0

while max(players_score)<max_score:
    turn_roll=input("would you like to roll (y)?:")
    if turn_roll.lower()!= "y":
        break

value = roll()
if value == 1:
    print("You rolled a 1! Your turn is done")
    break
else:
    current_score += value
print("You rolled a:", value)

print("Your score is:", current_score)


