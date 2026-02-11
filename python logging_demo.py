import logging
import os
import pickle
from datetime import datetime

# -------------------------
# Logging Configuration
# -------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)

DATA_FILE = "students.pkl"


# -------------------------
# Helper Functions
# -------------------------

def load_data():
    if not os.path.exists(DATA_FILE):
        logging.warning("Data file not found. Creating new file.")
        return {}

    try:
        with open(DATA_FILE, "rb") as f:
            data = pickle.load(f)
            logging.info("Data loaded successfully.")
            return data
    except Exception as e:
        logging.error(f"Failed to load data: {e}")
        return {}


def save_data(data):
    try:
        with open(DATA_FILE, "wb") as f:
            pickle.dump(data, f)
            logging.info("Data saved successfully.")
    except Exception as e:
        logging.error(f"Failed to save data: {e}")


def add_student():
    name = input("Enter student name: ")
    try:
        marks = int(input("Enter marks: "))
    except ValueError:
        logging.error("Invalid marks entered. Must be a number.")
        return

    data = load_data()
    data[name] = {
        "marks": marks,
        "last_updated": str(datetime.now())
    }

    save_data(data)
    logging.info(f"Student '{name}' added/updated.")


def view_students():
    data = load_data()
    if not data:
        logging.warning("No student records found.")
        return

    logging.info("Displaying student records:")
    for name, info in data.items():
        logging.info(f"{name} -> {info}")


# -------------------------
# Main Menu
# -------------------------

def main():
    while True:
        print("\n1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            logging.info("Program exited by user.")
            break
        else:
            logging.warning("Invalid menu choice.")


if __name__ == "__main__":
    logging.info("Application started.")
    main()
