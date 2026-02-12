import random
def initpoints(whichplayer):
    """Checks which player goes first"""
    double = "no"

    roll_one = random.randint(1, 6)
    roll_two = random.randint(1, 6)

    if roll_one == roll_two:
        double = "yes"

    total = roll_one + roll_two

    print(f"{whichplayer}| Roll 1: {roll_one}| Roll 2: {roll_two}| Total: {total}")
    return total, double


def y_n(question):
    """Asks user if they want to see instructions"""
    while True:

        response = input(question).lower()

        if response == "yes" or response == "y":
            print("This is a luck based game. pick a number to go up to, (Most prefrably above 13), you win, and vice versa."
                  f" The first roll is to determine who goes first.")
            return "yes"

        elif response == "no" or response == "n":
            return "no"

        else:
            print("Give me an yes or no answer.")
def intcheck():
    """Checks whether the input is a number."""
    error = "please enter a number higher than/equal to 1."

    while True:
        try:
            response = int(input("What is the game goal? "))
            if response < 1:
                print(error)
            else:
                return response


        except ValueError:
                print(error)

def makestat(state):
    """Statement decorator."""
    ends = decor
    print (f"\n{starts} {state} {ends}")
decor = "⋆｡𖦹°⭒˚｡⋆"
starts = "⋆｡°⭒˚𖦹｡⋆"
makestat("Welcome to the game.")
y_n("Do you want to see the Instructions?")

game_goal  = intcheck()

com_s = 0
user_s = 0
rounds = 0

gamehistory = []

while com_s < game_goal and user_s < game_goal:
    """Main Routine"""

    rounds += 1
    """Tells the current round."""
    makestat(f"Round {rounds}")
    inituser = initpoints("User")
    initcom = initpoints("Com")
    """Resets points"""
    user_p = inituser[0]
    com_p = initcom[0]
    """Adds score to points."""
    com_s += com_p
    user_s += user_p

    """adds a 1 to init if it's a double."""
    double_user = inituser[1]
    double_com = initcom[1]
    """Lets player know if anyone has a double."""
    if double_user == "yes":
        print("If you win, Points are doubled.")

    if double_com == "yes":
        """This is intentional."""
        print("If I win, Points are doubled for me.")
    """Chooses order of play."""
    first = "User"
    second = "Com"
    player1p = user_p
    player2p = com_p
    user_p = 0
    com_p = 0
    """Decides who goes first."""
    if user_p > com_p:
        makestat("You start.")
    if com_p > user_p:
        makestat("I start")
        player1p, player2p = player2p, player1p
        first, second = second, first
    if user_p == com_p:
        makestat("Go ahead.")
    """makes sure points are below game goal"""
    while player2p < game_goal and player1p < game_goal:
        """Script to end the round when players reach the game goal."""

        if player1p > game_goal:
            break
        if player2p > game_goal:
            break
        print()
        input("Press enter to continue this round\n")

        player1roll = random.randint(1, 6)

        player1p += player1roll

        print(f"{first}: Rolled a {player1roll} - has {player1p} points.")

        if player1p > game_goal:
            break

        player2roll = random.randint(1, 6)
        player2p += player2roll
        if player2p > game_goal:
            break

        print(f"{second}: Rolled a {player2roll} - has {player2p} points.")

        print(f"{first}: {player1p} | {second}: {player2p}")
    """Sets points to their respective player slots"""
    user_p = player1p
    com_p = player2p

    if first == "Com":
        """Switches around points if the first player is com, in order to record the points correctly."""
        user_p, com_p = com_p, user_p

    if user_p > com_p:
        win = "User"
        com_p = 0
        """Declares winner, resets loser's points"""
    else:
        win = "Com"
        user_p = 0


    gameres = f"Round {rounds}: User points {user_p} | Com points {com_p}, {win} wins ({user_s} | {com_s})"
    """Results of a game^"""

    gamehistory.append(gameres)
    """Doubles scores if they had a double bonus"""
    if win == "User" and double_user == "yes":
        user_p = user_p * 2

    if win == "Com" and double_com == "yes":
        com_p = com_p * 2

    makestat("Round Results:")
    makestat(f"User points: {user_p} | Com points: {com_p}")
    print()
makestat("Game Over")

if com_p > user_p:
    """Checks who won and tells who won."""
    makestat("The computer won.")
elif user_p > com_p:
    makestat("You won.")
"""Shows game history."""
makestat("Game History")

for item in gamehistory:
    makestat(item)