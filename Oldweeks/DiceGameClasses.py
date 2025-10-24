import random

import random

class Die:
    def __init__(self, sides):
        self.sides = sides
        self.faceup = 1
        self.possible_values = list(range(1, sides + 1))  

    def roll(self):
        self.faceup = random.choice(self.possible_values)
        return self.faceup

    def getFaceUp(self):
        return self.faceup

    def __add__(self, other):
        return self.faceup + other.faceup

    def __gt__(self, other):
        return self.faceup > other.faceup

class Player:
    def __init__(self, name):
        self.name = name
        self.die6 = Die(6)
        self.die10 = Die(10)

    def roll(self):
        return self.die6.roll() + self.die10.roll()

    def getName(self):
        return self.name

class HighTwoGame:
    def __init__(self, player1_name, player2_name):
        self.player1 = Player(player1_name)
        self.player2 = Player(player2_name)
        self.player1_wins = 0
        self.player2_wins = 0

    def playOneGame(self):
        player1_roll = self.player1.roll()
        player2_roll = self.player2.roll()

        print(f"{self.player1.getName()} rolled: {player1_roll}")
        print(f"{self.player2.getName()} rolled: {player2_roll}")

        if player1_roll > player2_roll:
            print(f"{self.player1.getName()} wins!")
            self.player1_wins += 1
        elif player2_roll > player1_roll:
            print(f"{self.player2.getName()} wins!")
            self.player2_wins += 1
        else:
            print("It's a tie!")

    def playManyGames(self, num_games):
        for _ in range(num_games):
            self.playOneGame()
            print()  

        print(f"After {num_games} games:")
        print(f"{self.player1.getName()} won {self.player1_wins} times")
        print(f"{self.player2.getName()} won {self.player2_wins} times")

        if self.player1_wins > self.player2_wins:
            print(f"{self.player1.getName()} is the overall winner!")
        elif self.player2_wins > self.player1_wins:
            print(f"{self.player2.getName()} is the overall winner!")
        else:
            print("It's a tie overall!")  
