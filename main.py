from inventory import Inventory


def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")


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
    equipment_id = read_text("Equipment ID: ").upper()

    if inventory.find_equipment(equipment_id):
        print("Error: an equipment with that ID already exists.")
        return

    brand = read_text("Brand: ")
    model = read_text("Model: ")
    quantity = read_quantity("Quantity: ")

    inventory.register_equipment(equipment_id, brand, model, quantity)
    print("Equipment registered successfully.")


def search_equipment(inventory):
    equipment_id = read_text("Enter the equipment ID: ").upper()
    equipment = inventory.find_equipment(equipment_id)

    if equipment:
        equipment.show_equipment()
    else:
        print("Equipment not found.")


def main():
    inventory = Inventory()

    while True:
        print("\nEQUIPMENT INVENTORY"
              "\n"
              "\n1. Register equipment"
              "\n2. View inventory"
              "\n3. Search equipment by ID"
              "\n4. Exit")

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
            print("Closing Program...")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()

def edit_equipment_menu(inventory):
    equipment_id = read_text("Equipment ID to edit: ").upper()
    if not inventory.find_equipment(equipment_id):
        print("Equipment not found.")
        return
    brand = read_text("New brand: ")
    model = read_text("New model: ")
    quantity = read_quantity("New quantity: ")
    if inventory.edit_equipment(equipment_id, brand, model, quantity):
        print("Equipment updated successfully.")

def remove_equipment_menu(inventory):
    equipment_id = read_text("Equipment ID to delete: ").upper()
    if inventory.remove_equipment(equipment_id):
        print("Equipment deleted successfully.")
    else:
        print("Equipment not found.")

def show_summary_menu(inventory):
    summary = inventory.generate_summary()
    print("\nSUMMARY")
    print(f"Total records: {summary['total_records']}")
    print(f"Total units: {summary['total_units']}")
    print(f"Max quantity: {summary['max_units']}")
    print(f"Min quantity: {summary['min_units']}")

def extra_menu():
    inventory = Inventory()
    while True:
        print("\nEXTRA OPERATIONS"
              "\n1. Edit equipment"
              "\n2. Delete equipment"
              "\n3. View summary"
              "\n4. Back / Exit")
        try:
            option = int(input("Please enter an option: "))
        except ValueError:
            print("Invalid option.")
            continue
        if option == 1:
            edit_equipment_menu(inventory)
        elif option == 2:
            remove_equipment_menu(inventory)
        elif option == 3:
            show_summary_menu(inventory)
        elif option == 4:
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
    main()
