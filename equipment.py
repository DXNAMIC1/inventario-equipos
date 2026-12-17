class Equipment:

    def __init__(self, equipment_id, brand, model, quantity):
        self.equipment_id = equipment_id
        self.brand = brand
        self.model = model
        self.quantity = quantity

    def show_equipment(self):
        print(f"ID: {self.equipment_id}\n Brand: {self.brand}\n Model: {self.model}\n Quantity: {self.quantity} units")

    def modify_data(self, brand, model, quantity):
        self.brand = brand
        self.model = model
        self.quantity = quantity

    def to_row(self):
        return [self.equipment_id, self.brand, self.model, self.quantity]
