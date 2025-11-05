#Gr 9 Term 2
#Algorithms & Coding: Modular Programming

def intro():
    print("Welcome to the Adventure Game!")
    print("You are standing at a fork in the road.")

def choose_path():
    path = input("Do you go left, right or forward? (left/right/forward): ")
    return path

def left_path():
    print("You walk into a spooky forest. A wolf howls in the distance...")

def right_path():
    print("You find a treasure chest full of gold and sparkly gems!")
def forward_path():
    print("You walk onwards and forwards into the great unknown forest!")
def end_game():
    print("Thanks for playing. Goodbye!")

# Main program flow
intro()
choice = choose_path()

if choice == "left":
    left_path()
elif choice == "right":
    right_path()
elif choice == "forward":
    forward_path()
else:
    print("You stand still and the game ends...")

end_game()

