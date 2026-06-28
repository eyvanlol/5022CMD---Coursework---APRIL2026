# ============================================================
# Question 1: Hash Table with Linear Probing (Open Addressing)
# Pharmacy Management System
# ============================================================

# -----------------------------------------------------------
# Medicine Class - Entity Class
# -----------------------------------------------------------
class Medicine:
    def __init__(self, medicine_id, name, category, price, quantity, expiry_date):
        self.medicine_id = medicine_id    # int - unique ID used as hash key
        self.name = name                   # str - medicine name
        self.category = category           # str - tablet, syrup, supplement, etc.
        self.price = price                 # float - price per unit
        self.quantity = quantity           # int - stock quantity
        self.expiry_date = expiry_date     # str - expiry date

    def __str__(self):
        return (f"ID: {self.medicine_id}, Name: {self.name}, Category: {self.category}, "
                f"Price: ${self.price}, Qty: {self.quantity}, Exp: {self.expiry_date}")


# -----------------------------------------------------------
# Hash Table with Linear Probing
# -----------------------------------------------------------
class HashTable:
    def __init__(self, size=20):
        self.size = size
        # Bucket structure: one-dimensional array (Python list)
        self.table = [None] * size
        self.count = 0

    def hash(self, key):
        """Simple hash function using modulo."""
        return key % self.size

    def insert(self, medicine):
        """Insert medicine using linear probing."""
        if self.count >= self.size:
            print("Hash table is full!")
            return False

        index = self.hash(medicine.medicine_id)

        # Linear probing: keep checking next slot until empty
        while self.table[index] is not None:
            # If same ID exists, update it
            if self.table[index].medicine_id == medicine.medicine_id:
                self.table[index] = medicine
                return True
            index = (index + 1) % self.size  # probe next slot

        # Found empty slot
        self.table[index] = medicine
        self.count += 1
        return True

    def search(self, medicine_id):
        """Search for medicine by ID using linear probing."""
        index = self.hash(medicine_id)
        start_index = index

        while self.table[index] is not None:
            if self.table[index].medicine_id == medicine_id:
                return self.table[index]
            index = (index + 1) % self.size
            # Stop if we've checked all slots
            if index == start_index:
                break

        return None

    def display(self):
        """Display all medicines in the hash table."""
        print("\n" + "=" * 70)
        print("PHARMACY INVENTORY")
        print("=" * 70)
        print(f"{'Index':<8} {'ID':<8} {'Name':<20} {'Category':<12} {'Price':<8} {'Qty':<6}")
        print("-" * 70)

        for i in range(self.size):
            if self.table[i] is not None:
                med = self.table[i]
                print(f"{i:<8} {med.medicine_id:<8} {med.name:<20} {med.category:<12} "
                      f"${med.price:<7.2f} {med.quantity:<6}")
            else:
                print(f"{i:<8} {'---':<8} {'(empty)':<20} {'---':<12} {'---':<8} {'---':<6}")

        print("=" * 70)
        print(f"Total medicines: {self.count} / {self.size}")


# -----------------------------------------------------------
# Performance Comparison: Hash Table vs Array
# -----------------------------------------------------------
import time
import random


def array_search(array, medicine_id):
    """Linear search through a one-dimensional array."""
    for med in array:
        if med.medicine_id == medicine_id:
            return med
    return None


def run_experiment():
    """Compare hash table search vs array search."""
    sizes = [50, 100, 200, 500]

    print("=" * 70)
    print("PERFORMANCE COMPARISON: Hash Table vs Array")
    print("=" * 70)

    for n in sizes:
        print(f"\n--- Testing with {n} medicines ---")

        # Create hash table and array with same data
        ht = HashTable(size=n * 2)
        array = []

        # Insert random medicines
        for i in range(n):
            med = Medicine(
                medicine_id=1000 + i,
                name=f"Med_{i}",
                category=random.choice(["Tablet", "Syrup", "Supplement"]),
                price=round(random.uniform(5, 100), 2),
                quantity=random.randint(10, 200),
                expiry_date="2027-12-31"
            )
            ht.insert(med)
            array.append(med)

        # Test 1: Search EXISTING key
        existing_id = 1000 + (n // 2)
        iterations = 1000

        # Hash table search time
        start = time.perf_counter()
        for _ in range(iterations):
            result = ht.search(existing_id)
        ht_time = (time.perf_counter() - start) / iterations

        # Array search time
        start = time.perf_counter()
        for _ in range(iterations):
            result = array_search(array, existing_id)
        arr_time = (time.perf_counter() - start) / iterations

        print(f"\n  Search EXISTING key (ID: {existing_id})")
        print(f"    Hash Table: {ht_time * 1000000:.2f} microseconds")
        print(f"    Array:      {arr_time * 1000000:.2f} microseconds")
        print(f"    Speedup:    {arr_time / ht_time:.1f}x faster")

        # Test 2: Search NON-EXISTING key
        missing_id = 999999

        start = time.perf_counter()
        for _ in range(iterations):
            result = ht.search(missing_id)
        ht_time = (time.perf_counter() - start) / iterations

        start = time.perf_counter()
        for _ in range(iterations):
            result = array_search(array, missing_id)
        arr_time = (time.perf_counter() - start) / iterations

        print(f"\n  Search NON-EXISTING key (ID: {missing_id})")
        print(f"    Hash Table: {ht_time * 1000000:.2f} microseconds")
        print(f"    Array:      {arr_time * 1000000:.2f} microseconds")
        print(f"    Speedup:    {arr_time / ht_time:.1f}x faster")


# -----------------------------------------------------------
# Main Program
# -----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 70)
    print("PHARMACY INVENTORY SYSTEM - HASH TABLE (LINEAR PROBING)")
    print("=" * 70)

    # Create hash table
    ht = HashTable(size=20)

    # Insert predefined sample records
    medicines = [
        Medicine(1001, "Paracetamol", "Tablet", 12.50, 200, "2027-06-15"),
        Medicine(1002, "Amoxicillin", "Capsule", 25.00, 150, "2027-03-20"),
        Medicine(1003, "Cough Syrup", "Syrup", 18.90, 80, "2026-12-10"),
        Medicine(1004, "Vitamin C", "Supplement", 35.00, 300, "2028-01-05"),
        Medicine(1005, "Ibuprofen", "Tablet", 15.00, 250, "2027-08-30"),
        Medicine(1006, "Antibiotic Cream", "Cream", 22.50, 60, "2026-11-15"),
        Medicine(1007, "Calcium Tablets", "Supplement", 28.00, 180, "2028-02-20"),
        Medicine(1008, "Antihistamine", "Tablet", 19.50, 120, "2027-05-10"),
    ]

    print("\nInserting sample records...")
    for med in medicines:
        ht.insert(med)
        print(f"  Inserted: {med.name}")

    # Display hash table
    ht.display()

    # Search operations
    print("\n--- Search Operations ---")
    result = ht.search(1003)
    if result:
        print(f"Found: {result}")
    else:
        print("Medicine not found")

    result = ht.search(9999)
    if result:
        print(f"Found: {result}")
    else:
        print("Medicine ID 9999 not found")

    # Run performance experiment
    print("\n")
    run_experiment()