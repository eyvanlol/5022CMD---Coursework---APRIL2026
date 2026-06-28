# ============================================================
# Question 2: Divide and Conquer Algorithm
# Transaction Sorting and Searching System
# MANDATORY FEATURES ONLY
# ============================================================

import time


# -----------------------------------------------------------
# Transaction Entity Class
# -----------------------------------------------------------
class Transaction:
    """Entity class representing a customer transaction."""

    def __init__(self, transaction_id, customer_name, product_name, amount, transaction_date):
        self.transaction_id = transaction_id      # int - unique ID, used as sort/search key
        self.customer_name = customer_name        # str - customer name
        self.product_name = product_name          # str - product purchased
        self.amount = amount                      # float - transaction amount
        self.transaction_date = transaction_date  # str - date in YYYY-MM-DD format

    def __str__(self):
        return (f"ID: {self.transaction_id}, Customer: {self.customer_name}, "
                f"Product: {self.product_name}, Amount: ${self.amount:.2f}, "
                f"Date: {self.transaction_date}")


# -----------------------------------------------------------
# Merge Sort (Divide and Conquer)
# -----------------------------------------------------------
def merge_sort(transactions):
    """
    Divide and Conquer Merge Sort.
    Divide: Split array into halves
    Conquer: Recursively sort each half
    Combine: Merge two sorted halves
    """
    # Base case: array with 0 or 1 element is already sorted
    if len(transactions) <= 1:
        return transactions

    # DIVIDE: Split array into two halves
    mid = len(transactions) // 2
    left_half = transactions[:mid]
    right_half = transactions[mid:]

    # CONQUER: Recursively sort both halves
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    # COMBINE: Merge the two sorted halves
    return merge(left_sorted, right_sorted)


def merge(left, right):
    """Combine step: Merge two sorted arrays into one sorted array."""
    merged = []
    left_idx = 0
    right_idx = 0

    # Compare elements from both arrays and add the smaller one
    while left_idx < len(left) and right_idx < len(right):
        if left[left_idx].transaction_id <= right[right_idx].transaction_id:
            merged.append(left[left_idx])
            left_idx += 1
        else:
            merged.append(right[right_idx])
            right_idx += 1

    # Add remaining elements from left array
    while left_idx < len(left):
        merged.append(left[left_idx])
        left_idx += 1

    # Add remaining elements from right array
    while right_idx < len(right):
        merged.append(right[right_idx])
        right_idx += 1

    return merged


# -----------------------------------------------------------
# Binary Search (Divide and Conquer)
# -----------------------------------------------------------
def binary_search(transactions, target_id):
    """
    Divide and Conquer Binary Search.
    Divide: Find middle element
    Conquer: Compare with target, search left or right half
    Base case: Found target or empty subarray
    """
    left = 0
    right = len(transactions) - 1

    while left <= right:
        # Find middle index
        mid = (left + right) // 2

        # CONQUER: Compare middle element with target
        if transactions[mid].transaction_id == target_id:
            return transactions[mid]  # Found!

        # DIVIDE: Search appropriate half
        elif transactions[mid].transaction_id < target_id:
            left = mid + 1  # Target is in right half
        else:
            right = mid - 1  # Target is in left half

    return None  # Target not found


# -----------------------------------------------------------
# Linear Search (for comparison)
# -----------------------------------------------------------
def linear_search(transactions, target_id):
    """Linear search through array for comparison purposes."""
    for transaction in transactions:
        if transaction.transaction_id == target_id:
            return transaction
    return None


# -----------------------------------------------------------
# Display Functions
# -----------------------------------------------------------
def display_transactions(transactions, title="TRANSACTION LIST"):
    """Display all transactions in a formatted table."""
    print("\n" + "=" * 90)
    print(f"  {title}")
    print("=" * 90)
    print(f"  {'ID':<8} {'Customer':<18} {'Product':<25} {'Amount':<12} {'Date':<12}")
    print("-" * 90)

    if not transactions:
        print("  No transactions to display.")
        return

    for t in transactions:
        print(f"  {t.transaction_id:<8} {t.customer_name:<18} {t.product_name:<25} "
              f"${t.amount:<11.2f} {t.transaction_date:<12}")

    print("=" * 90)
    print(f"  Total transactions: {len(transactions)}")


# -----------------------------------------------------------
# Performance Comparison
# -----------------------------------------------------------
def compare_performance():
    """Compare Binary Search vs Linear Search performance."""
    print("\n" + "=" * 70)
    print("PERFORMANCE COMPARISON: Binary Search vs Linear Search")
    print("=" * 70)

    # Use the current dataset (already sorted for binary search)
    sorted_data = merge_sort(transactions.copy())

    # Test with EXISTING key (middle element)
    target_existing = sorted_data[len(sorted_data) // 2].transaction_id

    print(f"\n--- Search EXISTING key (ID: {target_existing}) ---")

    # Binary Search time
    start = time.perf_counter()
    for _ in range(1000):
        result = binary_search(sorted_data, target_existing)
    binary_time = (time.perf_counter() - start) / 1000

    # Linear Search time
    start = time.perf_counter()
    for _ in range(1000):
        result = linear_search(transactions, target_existing)
    linear_time = (time.perf_counter() - start) / 1000

    print(f"  Binary Search: {binary_time * 1000000:.2f} microseconds")
    print(f"  Linear Search:   {linear_time * 1000000:.2f} microseconds")
    print(f"  Binary Search is {linear_time / binary_time:.1f}x faster")

    # Test with NON-EXISTING key
    target_missing = 999999

    print(f"\n--- Search NON-EXISTING key (ID: {target_missing}) ---")

    start = time.perf_counter()
    for _ in range(1000):
        result = binary_search(sorted_data, target_missing)
    binary_time = (time.perf_counter() - start) / 1000

    start = time.perf_counter()
    for _ in range(1000):
        result = linear_search(transactions, target_missing)
    linear_time = (time.perf_counter() - start) / 1000

    print(f"  Binary Search: {binary_time * 1000000:.2f} microseconds")
    print(f"  Linear Search:   {linear_time * 1000000:.2f} microseconds")
    print(f"  Binary Search is {linear_time / binary_time:.1f}x faster")


# -----------------------------------------------------------
# Menu-Driven Program
# -----------------------------------------------------------
def display_menu():
    """Display the main menu."""
    print("\n" + "=" * 60)
    print("  ONLINE SHOPPING TRANSACTION SYSTEM")
    print("=" * 60)
    print("  1. Display All Transactions")
    print("  2. Sort Transactions (Merge Sort)")
    print("  3. Search Transaction (Binary Search)")
    print("  4. Search Transaction (Linear Search)")
    print("  5. Compare Performance")
    print("  0. Exit")
    print("=" * 60)


# -----------------------------------------------------------
# Main Program
# -----------------------------------------------------------
if __name__ == "__main__":
    # Create dataset of 15 transactions (unsorted)
    transactions = [
        Transaction(5025, "Alice Johnson", "Wireless Mouse", 45.99, "2026-03-15"),
        Transaction(1003, "Bob Smith", "Mechanical Keyboard", 129.50, "2026-01-20"),
        Transaction(8871, "Charlie Brown", "USB-C Hub", 59.99, "2026-04-10"),
        Transaction(3344, "Diana Prince", "Monitor Stand", 89.00, "2026-02-28"),
        Transaction(1209, "Evan Wright", "Webcam HD", 75.50, "2026-05-05"),
        Transaction(5567, "Fiona Green", "Laptop Stand", 35.00, "2026-03-22"),
        Transaction(2234, "George Hall", "Noise Cancelling Headphones", 199.99, "2026-06-01"),
        Transaction(9901, "Hannah Lee", "Portable SSD 1TB", 89.99, "2026-01-15"),
        Transaction(4456, "Ian Clark", "Gaming Mouse Pad", 24.99, "2026-04-18"),
        Transaction(7788, "Julia Adams", "Bluetooth Speaker", 55.00, "2026-02-14"),
        Transaction(1123, "Kevin Moore", "Smart Watch", 199.00, "2026-05-20"),
        Transaction(6677, "Laura White", "Tablet Case", 29.99, "2026-03-08"),
        Transaction(3399, "Mike Brown", "Wireless Charger", 39.50, "2026-01-30"),
        Transaction(8844, "Nancy Davis", "Desk Lamp LED", 42.00, "2026-04-25"),
        Transaction(2255, "Oscar Wilson", "Ergonomic Chair", 299.99, "2026-02-10"),
    ]

    sorted_transactions = None

    print("\n" + "=" * 60)
    print("  Welcome to Online Shopping Transaction System!")
    print("  Initial dataset loaded with 15 transactions.")
    print("=" * 60)

    # Display unsorted data first
    print("\n  --- Array BEFORE sorting ---")
    display_transactions(transactions, "TRANSACTIONS (UNSORTED)")

    # Sort and display
    print("\n  --- Performing Merge Sort ---")
    sorted_transactions = merge_sort(transactions.copy())
    print("  Sorting complete!")
    display_transactions(sorted_transactions, "TRANSACTIONS (SORTED BY ID)")

    # Search demonstrations
    print("\n" + "=" * 60)
    print("  SEARCH DEMONSTRATIONS")
    print("=" * 60)

    # Search existing
    existing_id = 3344
    print(f"\n  Searching for EXISTING transaction (ID: {existing_id})...")
    result = binary_search(sorted_transactions, existing_id)
    if result:
        print(f"  [FOUND] {result}")
    else:
        print(f"  [NOT FOUND]")

    # Search non-existing
    missing_id = 9999
    print(f"\n  Searching for NON-EXISTING transaction (ID: {missing_id})...")
    result = binary_search(sorted_transactions, missing_id)
    if result:
        print(f"  [FOUND] {result}")
    else:
        print(f"  [NOT FOUND] Transaction ID {missing_id} does not exist.")

    # Performance comparison
    print("\n")
    compare_performance()

    # Start menu
    print("\n" + "=" * 60)
    print("  Starting Interactive Menu...")
    print("=" * 60)

    while True:
        display_menu()
        choice = input("  Enter your choice (0-5): ").strip()

        if choice == "1":
            # Display All Transactions
            display_transactions(transactions, "ALL TRANSACTIONS (UNSORTED)")
            if sorted_transactions:
                display_transactions(sorted_transactions, "ALL TRANSACTIONS (SORTED)")

        elif choice == "2":
            # Sort using Merge Sort
            print("\n  --- Merge Sort (Divide and Conquer) ---")
            print("  Step 1 - DIVIDE: Split array into two halves")
            print("  Step 2 - CONQUER: Recursively sort each half")
            print("  Step 3 - COMBINE: Merge two sorted halves together")

            start = time.perf_counter()
            sorted_transactions = merge_sort(transactions.copy())
            sort_time = time.perf_counter() - start

            print(f"\n  Sorting completed in {sort_time * 1000:.4f} ms")
            display_transactions(sorted_transactions, "TRANSACTIONS SORTED BY ID")

        elif choice == "3":
            # Binary Search
            if not sorted_transactions:
                print("\n  Please sort transactions first (Option 2)!")
                continue

            try:
                target_id = int(input("  Enter Transaction ID to search: "))
                start = time.perf_counter()
                result = binary_search(sorted_transactions, target_id)
                search_time = time.perf_counter() - start

                if result:
                    print(f"\n  [FOUND in {search_time * 1000000:.2f} μs]")
                    print(f"  {result}")
                else:
                    print(f"\n  [NOT FOUND] Transaction ID {target_id} does not exist.")
            except ValueError:
                print("  Invalid input! Please enter a valid integer ID.")

        elif choice == "4":
            # Linear Search
            try:
                target_id = int(input("  Enter Transaction ID to search: "))
                start = time.perf_counter()
                result = linear_search(transactions, target_id)
                search_time = time.perf_counter() - start

                if result:
                    print(f"\n  [FOUND in {search_time * 1000000:.2f} μs]")
                    print(f"  {result}")
                else:
                    print(f"\n  [NOT FOUND] Transaction ID {target_id} does not exist.")
            except ValueError:
                print("  Invalid input! Please enter a valid integer ID.")

        elif choice == "5":
            # Compare Performance
            compare_performance()

        elif choice == "0":
            print("\n  Thank you for using the system. Goodbye!")
            break

        else:
            print("\n  Invalid choice! Please enter 0-5.")