from equipment import Equipment


class Inventory:

    def __init__(self):
        self.equipments = {}

    def register_equipment(self, equipment_id, brand, model, quantity):
        if equipment_id in self.equipments:
            return False

        self.equipments[equipment_id] = Equipment(equipment_id, brand, model, quantity)
        return True

    def find_equipment(self, equipment_id):
        return self.equipments.get(equipment_id)

    def show_inventory(self):
        if not self.equipments:
            print("The inventory is empty.")
            return

        for equipment in self.equipments.values():
            equipment.show_equipment()
            print("-" * 20)
