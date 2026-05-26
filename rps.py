import random

def game_win(user, computer):
    if user == computer:
        return None
    
    # rock vs paper
    if user == "p" and computer == "r":
        return True
    if user == "r" and computer == "p":
        return False
    
    # paper vs scissors
    if user == "s" and computer == "p":
        return True
    if user == "p" and computer == "s":
        return False
    
    # rock vs scissors
    if user == "r"  and computer == "s":
        return True
    if user == "s" and computer == "r":
        return False
    


rand_no = random.randint(1, 3)

print("Computer's turn: Rock(r), Paper(p), Scissors(s)")
if rand_no == 1:
    computer = "r"

elif rand_no == 2:
    computer = "p"

else :
    computer = "s"

user = input("Your turn: Rock(r), Paper(p), Scissors(s): ").lower()


result = game_win(user, computer)     #Return True if win, False for lose, None for draw
print(f"\nYou chose:{user}")
print(f"\nComputer chose:{computer}")

if result is None:
    print("It's a draw!")
elif result:
    print("You win!")
else:
    print("You lose!")