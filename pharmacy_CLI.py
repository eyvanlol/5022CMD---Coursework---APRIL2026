# ============================================================
# PHARMACY INVENTORY SYSTEM - COMMAND LINE INTERFACE
# Uses Hash Table with Linear Probing
# MANDATORY FEATURES ONLY: Display, Insert, Search
# ============================================================

class Medicine:
    """Entity class representing a pharmacy product."""

    def __init__(self, medicine_id, name, category, price, quantity, expiry_date):
        self.medicine_id = medicine_id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
        self.expiry_date = expiry_date

    def __repr__(self):
        return (f"Medicine({self.medicine_id}, '{self.name}', '{self.category}', "
                f"${self.price}, qty={self.quantity}, exp={self.expiry_date})")

    def get_stock_value(self):
        return self.price * self.quantity


class HashTableLinearProbing:
    """Hash Table with Linear Probing (Open Addressing)."""

    DELETED = object()

    def __init__(self, size=50):
        self.size = size
        self.table = [None] * size
        self.count = 0

    def _hash(self, key):
        return key % self.size

    def _probe(self, index):
        return (index + 1) % self.size

    def insert(self, medicine):
        if self.count >= self.size:
            print("Error: Hash table is full!")
            return False

        index = self._hash(medicine.medicine_id)

        while self.table[index] is not None and self.table[index] is not self.DELETED:
            if self.table[index].medicine_id == medicine.medicine_id:
                self.table[index] = medicine
                return True
            index = self._probe(index)

        self.table[index] = medicine
        self.count += 1
        return True

    def search(self, medicine_id):
        index = self._hash(medicine_id)
        original_index = index

        while self.table[index] is not None:
            if self.table[index] is not self.DELETED and self.table[index].medicine_id == medicine_id:
                return self.table[index]
            index = self._probe(index)
            if index == original_index:
                break

        return None

    def display_all(self):
        print("\n" + "=" * 80)
        print("PHARMACY INVENTORY - ALL MEDICINES")
        print("=" * 80)
        print(f"{'ID':<8} {'Name':<20} {'Category':<12} {'Price':<10} {'Qty':<8} {'Expiry':<12}")
        print("-" * 80)

        found = False
        for i in range(self.size):
            if self.table[i] is not None and self.table[i] is not self.DELETED:
                found = True
                med = self.table[i]
                print(f"{med.medicine_id:<8} {med.name:<20} {med.category:<12} "
                      f"${med.price:<9.2f} {med.quantity:<8} {med.expiry_date:<12}")

        if not found:
            print("No medicines in inventory!")
        print("=" * 80)
        print(f"Total medicines: {self.count}")


def display_menu():
    print("\n" + "=" * 50)
    print("  PHARMACY INVENTORY SYSTEM")
    print("=" * 50)
    print("  1. Display All Medicines")
    print("  2. Insert New Medicine")
    print("  3. Search Medicine by ID")
    print("  4. Exit")
    print("=" * 50)


def main():
    ht = HashTableLinearProbing(size=50)

    # Predefined sample records
    sample_medicines = [
        Medicine(1001, "Paracetamol", "Tablet", 12.50, 200, "2027-06-15"),
        Medicine(1002, "Amoxicillin", "Capsule", 25.00, 150, "2027-03-20"),
        Medicine(1003, "Cough Syrup", "Syrup", 18.90, 80, "2026-12-10"),
        Medicine(1004, "Vitamin C", "Supplement", 35.00, 300, "2028-01-05"),
        Medicine(1005, "Ibuprofen", "Tablet", 15.00, 250, "2027-08-30"),
        Medicine(1006, "Antibiotic Cream", "Cream", 22.50, 60, "2026-11-15"),
        Medicine(1007, "Calcium Tablets", "Supplement", 28.00, 180, "2028-02-20"),
        Medicine(1008, "Antihistamine", "Tablet", 19.50, 120, "2027-05-10"),
        Medicine(1009, "Cough Drops", "Tablet", 8.50, 500, "2027-09-15"),
        Medicine(1010, "Fish Oil", "Supplement", 45.00, 100, "2028-03-10"),
    ]

    print("Loading predefined sample records...")
    for med in sample_medicines:
        ht.insert(med)
    print(f"Loaded {len(sample_medicines)} medicines.")

    while True:
        display_menu()
        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            ht.display_all()

        elif choice == "2":
            print("\n--- Insert New Medicine ---")
            try:
                med_id = int(input("Medicine ID: "))
                name = input("Name: ")
                category = input("Category (Tablet/Syrup/Supplement/Capsule/Cream): ")
                price = float(input("Price ($): "))
                quantity = int(input("Quantity: "))
                expiry = input("Expiry Date (YYYY-MM-DD): ")

                new_med = Medicine(med_id, name, category, price, quantity, expiry)
                if ht.insert(new_med):
                    print("Medicine added successfully!")
                else:
                    print("Failed to add medicine.")
            except ValueError:
                print("Invalid input! Please enter correct data types.")

        elif choice == "3":
            print("\n--- Search Medicine ---")
            try:
                med_id = int(input("Enter Medicine ID to search: "))
                result = ht.search(med_id)
                if result:
                    print(f"\nFound: {result}")
                    print(f"Stock Value: ${result.get_stock_value():.2f}")
                else:
                    print(f"Medicine ID {med_id} not found!")
            except ValueError:
                print("Invalid ID! Please enter a number.")

        elif choice == "4":
            print("Thank you for using Pharmacy Inventory System. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter 1-4.")


if __name__ == "__main__":
    main()