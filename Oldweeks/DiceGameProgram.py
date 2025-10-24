"""
Pierre David
11/11/2024

This program...
"""

from DiceGameClasses import *


print("Game one:")
game1 = HighTwoGame("Matt", "Ashley")
game1.playOneGame()

print("")
print("Game two:")
game2 = HighTwoGame("Dexter", "Eugene")
game2.playOneGame()

print("\nMultiple games:")
game3 = HighTwoGame("Alice", "Bob")
game3.playManyGames(5) 
