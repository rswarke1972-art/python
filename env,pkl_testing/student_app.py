import os
import pickle
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get file name from .env
FILE_NAME = os.getenv("STUDENTS_RECORD_FILE")

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "rb") as f:
            return pickle.load(f)
    return {}

def save_data(data):
    with open(FILE_NAME, "wb") as f:
        pickle.dump(data, f)

def add_student(name, marks):
    data = load_data()
    data[name] = marks
    save_data(data)
    print(f"Student {name} added.")

def view_students():
    data = load_data()
    if not data:
        print("No records found.")
    else:
        for name, marks in data.items():
            print(f"{name}: {marks}")

def main():
    while True:
        print("\n1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            name = input("Enter student name: ")
            marks = input("Enter marks: ")
            add_student(name, marks)

        elif choice == "2":
            view_students()

        elif choice == "3":
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
