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

    def edit_equipment(self, equipment_id, brand, model, quantity):
        eq = self.equipments.get(equipment_id)
        if not eq:
            return False
        eq.modify_data(brand, model, quantity)
        return True

    def remove_equipment(self, equipment_id):
        if equipment_id not in self.equipments:
            return False
        del self.equipments[equipment_id]
        return True

    def generate_summary(self):
        quantities = []
        total_units = 0
        for eq in self.equipments.values():
            quantities.append(eq.quantity)
            total_units += eq.quantity
        summary = {
            "total_records": len(self.equipments),
            "total_units": total_units,
            "max_units": max(quantities) if quantities else 0,
            "min_units": min(quantities) if quantities else 0,
        }
        return summary
