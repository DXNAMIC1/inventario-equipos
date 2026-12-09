class Equipment:

    def __init__(self, equipment_id, brand, model, quantity):
        self.equipment_id = equipment_id
        self.brand = brand
        self.model = model
        self.quantity = quantity

    def show_equipment(self):
        print(f"ID: {self.equipment_id}\n Brand: {self.brand}\n Model: {self.model}\n Quantity: {self.quantity} units")
