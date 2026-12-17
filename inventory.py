import csv

from equipment import Equipment

CSV_HEADER = ["equipment_id", "brand", "model", "quantity"]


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

    def save_to_csv(self, filename):
        """Guarda el inventario en un CSV. Devuelve True si se guardó bien."""
        try:
            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(CSV_HEADER)
                for eq in self.equipments.values():
                    writer.writerow(eq.to_row())
            return True
        except OSError as error:
            print(f"Error saving the file: {error}")
            return False

    def load_from_csv(self, filename):
        """Carga el inventario desde un CSV.

        Devuelve (registros_cargados, filas_omitidas). Si el archivo no existe
        todavía (primera ejecución) devuelve (0, 0) sin error.
        """
        loaded = 0
        skipped = 0
        try:
            with open(filename, "r", newline="", encoding="utf-8") as file:
                reader = csv.reader(file)
                next(reader, None)  # saltar encabezado
                for row in reader:
                    if not row:
                        continue
                    if len(row) != 4:
                        skipped += 1
                        continue

                    equipment_id = row[0].strip().upper()
                    brand = row[1].strip()
                    model = row[2].strip()

                    try:
                        quantity = int(row[3])
                    except ValueError:
                        skipped += 1
                        continue

                    if not equipment_id or not brand or not model or quantity < 0:
                        skipped += 1
                        continue

                    if self.register_equipment(equipment_id, brand, model, quantity):
                        loaded += 1
                    else:
                        skipped += 1  # ID duplicado
        except FileNotFoundError:
            return 0, 0
        except (OSError, csv.Error) as error:
            print(f"Error reading the file: {error}")
        return loaded, skipped
