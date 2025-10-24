'''
04/09/2025
Goup Members :Akoiblin Pierre David,Sayid Kaba,Zergaw Gedeyon.
Group Project:
Our project consist to help clearly locate and direct students based on their academic year and food preferences. Students are assigned to a specific building and floor depending on those two factors. Once they arrive at their destination, they are seated at a table with others from their same major to help encourage relationships and better communication among peers with similar interests

'''
class Student:
    def __init__(self, name, year, major, food_choice):
        self.name = name
        self.year = year  # Freshman, Sophomore, Junior, Senior
        self.major = major  # e.g., Engineering, Arts, Sciences
        self.food_choice = food_choice  # e.g., Fast Food, Premium Dish, Pastry
        self.location_details = None

    def assign_location(self):
        location = Location(self.year, self.food_choice)
        self.location_details = location.determine_location()

    def __str__(self):
        return f"{self.name}, a {self.year} majoring in {self.major}, prefers {self.food_choice}."


class Location:
    def __init__(self, year, food_choice):
        self.year = year
        self.food_choice = food_choice
        self.building = None
        self.floor = None

    def determine_location(self):
        if self.year == "Freshman":
            self.building = "Building A"
        elif self.year == "Sophomore":
            self.building = "Building B"
        elif self.year == "Junior":
            self.building = "Building C"
        elif self.year == "Senior":
            self.building = "Building D"

        if self.food_choice == "Fast Food":
            self.floor = "1"
        elif self.food_choice == "Premium Dish":
            self.floor = "2"
        elif self.food_choice == "Pastry":
            self.floor = "3"

        return {"building": self.building, "floor": self.floor}


class MajorGroup:
    def __init__(self):
        self.tables = {}  # Dictionary to store tables grouped by major

    def assign_to_table(self, student):
        if student.major not in self.tables:
            self.tables[student.major] = []
        self.tables[student.major].append(student)

    def display_tables(self):
        for major, students in self.tables.items():
            print(f"\nTable for {major} students:")
            for student in students:
                loc = student.location_details
                print(f"  {student.name}, {student.year}, prefers {student.food_choice}, "
                      f"Building: {loc['building']}, Floor: {loc['floor']}")


def get_student_data():
    name = input("Enter student's name: ")
    year = input("Enter student's year (Freshman, Sophomore, Junior, Senior): ")
    major = input("Enter student's major (e.g., Engineering, Arts, Sciences): ")
    food_choice = input("Enter student's food preference (Fast Food, Premium Dish, Pastry): ")
    return Student(name, year, major, food_choice)


def main():
    print("Welcome to the Student Dining and Seating Program!")
    major_group = MajorGroup()

    while True:
        student = get_student_data()
        student.assign_location()
        major_group.assign_to_table(student)

        more = input("Would you like to add another student? (yes/no): ").strip().lower()
        if more != 'yes':
            break

    print("\nSeating Arrangements by Major:")
    major_group.display_tables()


if __name__ == "__main__":
    main()
