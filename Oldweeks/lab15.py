from FirstName_LastName_MyProgram import *

def main():
    attempts = 0
    while True:
        attempts += 1
        file_name = input("Enter the name of the file: ")
        try:
            process_data(file_name)
            print(f"Success!See output.txt. Total attempts: {attempts}")
            break
        except FileNotFoundError:
            print(f"Error: File '{file_name}' not found.")
            retry = input("Would you like to enter a different file name? (yes/no): ").lower()
            if retry != 'yes':
                print(f"Total attempts: {attempts}")
                break

if __name__ == "__main__":
    main()
