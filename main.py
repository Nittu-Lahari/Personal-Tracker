import os

DATA_FILE = "personal_tracker.txt"

# Load existing data
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            data = [line.strip() for line in f.readlines()]
        return data
    else:
        return []

# Save data
def save_data(data):
    with open(DATA_FILE, "w") as f:
        for item in data:
            f.write(item + "\n")

# Display menu
def show_menu():
    print("\n=== Personal Tracker ===")
    print("1. List items")
    print("2. Add item")
    print("3. Update item")
    print("4. Exit")

# List items
def list_items(data):
    if not data:
        print("No items found.")
    else:
        print("\nYour items:")
        for i, item in enumerate(data, 1):
            print(f"{i}. {item}")

# Add item
def add_item(data):
    new_item = input("Enter new item: ").strip()
    if new_item:
        data.append(new_item)
        print(f"Added: {new_item}")
    else:
        print("No item entered!")

# Update item
def update_item(data):
    list_items(data)
    if data:
        try:
            idx = int(input("Enter item number to update: "))
            if 1 <= idx <= len(data):
                new_value = input("Enter new value: ").strip()
                if new_value:
                    old_value = data[idx-1]
                    data[idx-1] = new_value
                    print(f"Updated '{old_value}' to '{new_value}'")
                else:
                    print("No value entered. Update cancelled.")
            else:
                print("Invalid item number!")
        except ValueError:
            print("Please enter a valid number.")

# Main loop
def main():
    data = load_data()
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            list_items(data)
        elif choice == "2":
            add_item(data)
            save_data(data)
        elif choice == "3":
            update_item(data)
            save_data(data)
        elif choice == "4":
            save_data(data)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if _name_ == "_main_":
    main()
