import random
def check(user_input, computer_input):

    if user_input == "S" and computer_input == "S":
        return "Draw"
    elif user_input == "S" and computer_input == "W":
        return "User wins!"
    elif user_input == "S" and computer_input == "G":
        return "Computer wins!"
    elif user_input == "W" and computer_input == "S":
        return "Computer wins!"
    elif user_input == "W" and computer_input == "W":
        return "Draw"
    elif user_input == "W" and computer_input == "G":
        return "User wins!"
    elif user_input == "G" and computer_input == "S":
        return "User wins!"
    elif user_input == "G" and computer_input == "W":
        return "Computer wins!"
    elif user_input == "G" and computer_input == "G":
        return "Draw"


computer = random.choice(["S", "W", "G"])
user = input("Choose either Snake(S), Water(W), Gun(G), or 0 to Quit:").upper()
while user != "0": 
    if user not in ["S", "W", "G"]:
        print("Invalid input!")
    else:
        print("Computer's choice:", computer)
        print("Your choice:", user)

        result = check(user,computer)

        print(result)

    computer = random.choice(["S", "W", "G"])
    user = input("Choose either Snake(S), Water(W), Gun(G), or 0 to Quit:").upper()
