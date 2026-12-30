import json # Used to read and write in JSON format
import os   # Used to check if the file exists

# Name of the file where data will be stored locally
DATA_FILE = "deadlines.json"    

def load_deadlines():
    # Check if the data file exists before trying to read it
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)  # Convert JSON data back into a Python list
    return [] # Return an empty list if the file doesn't exist

def save_deadlines(deadlines):
    with open (DATA_FILE, "w") as file:
        json.dump(deadlines, file, indent=2)  # Formats the JSON data with an indentation of 2 spaces for better readability

def show_deadlines(deadlines):
    if not deadlines:
        print("\nNo deadlines found.\n")
        return

    print("\n--- Your Deadlines ---\n")
    for i, item in enumerate(deadlines, start=1):
        status = "✅" if item["done"] else "⏳"
        print (f"{i}. [{status}] {item['title']} (Due: {item['due']})")
    print()

def add_deadline(deadlines):
    title = input("Assignment name: ").strip()
    due = input("Due date (e.g. 2027-01-15): ").strip()

    deadlines.append({"title": title, "due": due, "done": False})
    save_deadlines(deadlines)
    print()

def delete_deadline(deadlines):
    try:
        choice = int(input("Enter a number to delete: "))
        # Make sure of valid choice
        if 1 <= choice <= len(deadlines):
            del deadlines[choice - 1]
        else:
            print("Invalid number\n")
    except ValueError:
        # Error if the user types a letter instead of a number
        print("Enter a valid number.\n")
     
    print()

def mark_done(deadlines):
    show_deadlines(deadlines)
    if not deadlines:
        return  # Nothing to mark if the list is empty

    try:
        choice = int(input("Enter a number to mark as done: "))
        # Make sure of valid choice
        if 1 <= choice <= len(deadlines):
            deadlines[choice - 1]["done"] = True
            save_deadlines(deadlines)
            print("Marked as done!\n")
        else:
            print("Invalid number\n")
    except ValueError:
        # Error if the user types a letter instead of a number
        print("Enter a valid number.\n") 

def main():
    deadlines = load_deadlines()    # Loads any existing deadlines on startup

    while True:
        print("1. View deadlines")
        print("2. Add deadline")
        print("3. Mark deadline as done")
        print("4. Delete deadline")
        print("9. Quit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            show_deadlines(deadlines)
        elif choice == "2":
            add_deadline(deadlines)
        elif choice == "3":
            mark_done(deadlines)
        elif choice == "4":
            delete_deadline(deadlines)
        elif choice == "9":
            print("Goodbye!")
            break
        else: print("Invalid option, try again\n")

if __name__ == "__main__":
    main()