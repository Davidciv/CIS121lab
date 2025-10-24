"""
#Name:Pierre David Akoiblin
#Date:03/21/2024

This implements the RoboFriend class.
"""

class RoboFriend:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def stateName(self):
        print(f"Hello. My name is {self.name}.")

    def stateAge(self):
        print(f"I'm {self.age} years old.")
