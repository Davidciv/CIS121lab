import random

class Die:
    def __init__(self, sides):
        self.sides = sides
        self.value = 1  
    def roll(self):
        self.value = random.randint(1, self.sides)
        return self.value

    def getValue(self):
        return self.value

    def __str__(self):
        return str(self.value)

    def __add__(self, other):
        return self.value + other.value

    def __gt__(self, other):
        return self.value > other.value

class Player:
    def __init__(self, name):
        self.name = name
        self.die6 = Die(6)
        self.die10 = Die(10)

    def rollDice(self):
        self.die6.roll()
        self.die10.roll()

    def getDiceValue(self):
        return self.die6.getValue() + self.die10.getValue()

    def __str__(self):
        return f"{self.name}: Die6 = {self.die6.getValue()}, Die10 = {self.die10.getValue()}"

class HighTwoGame:
    def __init__(self, player1_name, player2_name):
        self.player1 = Player(player1_name)
        self.player2 = Player(player2_name)

    def playOneGame(self):
        self.player1.rollDice()
        self.player2.rollDice()

        player1_total = self.player1.getDiceValue()
        player2_total = self.player2.getDiceValue()

        print(f"{self.player1.name} rolled a total of: {player1_total}")
        print(f"{self.player2.name} rolled a total of: {player2_total}")

        if player1_total > player2_total:
            print(f"{self.player1.name} wins!")
        elif player2_total > player1_total:
            print(f"{self.player2.name} wins!")
        else:
            print("It's a tie!")

    def playManyGames(self, num_games):
        player1_wins = 0
        player2_wins = 0

        for _ in range(num_games):
            self.player1.rollDice()
            self.player2.rollDice()

            player1_total = self.player1.getDiceValue()
            player2_total = self.player2.getDiceValue()

            if player1_total > player2_total:
                player1_wins += 1
            elif player2_total > player1_total:
                player2_wins += 1

        print(f"\nAfter {num_games} games:")
        print(f"{self.player1.name} won {player1_wins} games.")
        print(f"{self.player2.name} won {player2_wins} games.")

        if player1_wins > player2_wins:
            print(f"Overall winner: {self.player1.name}!")
        elif player2_wins > player1_wins:
            print(f"Overall winner: {self.player2.name}!")
        else:
            print("Overall result: It's a tie!")
