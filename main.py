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
