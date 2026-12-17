import re

from inventory import Inventory

DATA_FILE = "inventory.csv"
ID_PATTERN = re.compile(r"^[A-Z0-9_-]+$")


def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")


def read_id(prompt):
    while True:
        equipment_id = read_text(prompt).upper()
        if ID_PATTERN.match(equipment_id):
            return equipment_id
        print("The ID can only contain letters, numbers, '-' and '_' (no spaces).")


def read_quantity(prompt):
    while True:
        try:
            quantity = int(input(prompt))
            if quantity < 0:
                print("The quantity cannot be negative.")
                continue
            return quantity
        except ValueError:
            print("Please enter a valid whole number.")


def register_equipment(inventory):
    equipment_id = read_id("Equipment ID: ")

    if inventory.find_equipment(equipment_id):
        print("Error: an equipment with that ID already exists.")
        return

    brand = read_text("Brand: ")
    model = read_text("Model: ")
    quantity = read_quantity("Quantity: ")

    inventory.register_equipment(equipment_id, brand, model, quantity)
    if inventory.save_to_csv(DATA_FILE):
        print("Equipment registered and saved successfully.")


def search_equipment(inventory):
    equipment_id = read_id("Enter the equipment ID: ")
    equipment = inventory.find_equipment(equipment_id)

    if equipment:
        equipment.show_equipment()
    else:
        print("Equipment not found.")


def edit_equipment_menu(inventory):
    equipment_id = read_id("Equipment ID to edit: ")
    if not inventory.find_equipment(equipment_id):
        print("Equipment not found.")
        return
    brand = read_text("New brand: ")
    model = read_text("New model: ")
    quantity = read_quantity("New quantity: ")
    if inventory.edit_equipment(equipment_id, brand, model, quantity):
        if inventory.save_to_csv(DATA_FILE):
            print("Equipment updated and saved successfully.")


def remove_equipment_menu(inventory):
    equipment_id = read_id("Equipment ID to delete: ")
    if inventory.remove_equipment(equipment_id):
        if inventory.save_to_csv(DATA_FILE):
            print("Equipment deleted and saved successfully.")
    else:
        print("Equipment not found.")


def show_summary_menu(inventory):
    summary = inventory.generate_summary()
    print("\nSUMMARY")
    print(f"Total records: {summary['total_records']}")
    print(f"Total units: {summary['total_units']}")
    print(f"Max quantity: {summary['max_units']}")
    print(f"Min quantity: {summary['min_units']}")


def main():
    inventory = Inventory()

    loaded, skipped = inventory.load_from_csv(DATA_FILE)
    if loaded:
        print(f"{loaded} record(s) loaded from {DATA_FILE}.")
    if skipped:
        print(f"Warning: {skipped} invalid or duplicated row(s) were skipped.")

    while True:
        print("\nEQUIPMENT INVENTORY"
              "\n"
              "\n1. Register equipment"
              "\n2. View inventory"
              "\n3. Search equipment by ID"
              "\n4. Edit equipment"
              "\n5. Delete equipment"
              "\n6. View summary"
              "\n7. Exit")

        try:
            option = int(input("Please enter an option: "))
        except ValueError:
            print("Invalid option.")
            continue

        if option == 1:
            register_equipment(inventory)

        elif option == 2:
            inventory.show_inventory()

        elif option == 3:
            search_equipment(inventory)

        elif option == 4:
            edit_equipment_menu(inventory)

        elif option == 5:
            remove_equipment_menu(inventory)

        elif option == 6:
            show_summary_menu(inventory)

        elif option == 7:
            inventory.save_to_csv(DATA_FILE)
            print("Closing Program...")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
