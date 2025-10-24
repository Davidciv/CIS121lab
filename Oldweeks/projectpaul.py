# Student Grade Tracker
# This program allows the user to enter students and their test scores,
# calculates their average, assigns a letter grade, and saves the results to a file.

class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def calculate_average(self):
        if not self.scores:
            return 0
        return sum(self.scores) / len(self.scores)

    def get_letter_grade(self):
        avg = self.calculate_average()
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'

    def __str__(self):
        average = self.calculate_average()
        grade = self.get_letter_grade()
        return f"{self.name} - Average: {average:.2f}, Grade: {grade}"

def get_scores():
    scores = []
    while True:
        try:
            score = input("Enter a test score (or 'done' to finish): ")
            if score.lower() == 'done':
                break
            score = float(score)
            if 0 <= score <= 100:
                scores.append(score)
            else:
                print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")
    return scores

def save_to_file(student_list, filename="student_grades.txt"):
    with open(filename, "w") as file:
        for student in student_list:
            file.write(str(student) + "\n")
    print(f"\nAll results saved to {filename}.")

def main():
    students = []

    while True:
        name = input("\nEnter student name (or 'quit' to stop): ")
        if name.lower() == 'quit':
            break

        student = Student(name)
        print(f"Enter test scores for {name}:")
        scores = get_scores()
        for score in scores:
            student.add_score(score)

        students.append(student)
        print(f"\n{student}")

    if students:
        save_to_file(students)
    else:
        print("No student data entered.")

if __name__ == "__main__":
    main()
