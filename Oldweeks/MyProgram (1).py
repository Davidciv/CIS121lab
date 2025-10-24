"""
#Name:Pierre David Akoiblin
#Date:03/21/2025

#What does this do?
"""

from ClassFile import *
def main():
    # Creating instances of RoboFriend
    robo1 = RoboFriend("Ashley", 33)
    robo2 = RoboFriend("Dexter", 4)
    robo3 = RoboFriend("Eugene", 3)

    # Each robot introduces themselves and states their age
    robo1.stateName()
    robo1.stateAge()

    robo2.stateName()
    robo2.stateAge()

    robo3.stateName()
    robo3.stateAge()

if __name__ == "__main__":
    main()
