# ============================================================
# Question 3: Concurrent Processing
# Factorial Calculation with Multithreading
# ============================================================

import threading
import time

# -----------------------------------------------------------
# Step 1: Discuss Python Multithreading
# -----------------------------------------------------------
"""
Python supports multithreading through the threading module.
However, due to the Global Interpreter Lock (GIL), Python threads
do NOT run in true parallel on multiple CPU cores. Instead, they
run concurrently - meaning threads take turns executing on a
single core. The GIL ensures only one thread executes Python
bytecode at a time.

Therefore, in Python, multithreading provides CONCURRENT processing
(not parallel processing). For CPU-bound tasks like factorial
calculation, multithreading may not improve performance because
threads cannot run simultaneously on different cores.
"""


# -----------------------------------------------------------
# Step 2: Factorial Function with Big-O Analysis
# -----------------------------------------------------------
def factorial(n):
    """
    Calculate factorial of n using iterative approach.

    Big-O Analysis:
    - The loop runs from 2 to n, so n-1 iterations
    - Each iteration performs 1 multiplication (primitive operation)
    - Total primitive operations: n-1 ≈ n
    - Time Complexity: O(n)

    Primitive operations count:
    - result = 1          : 1 assignment
    - Loop condition check: n times
    - result *= i       : n-1 multiplications + n-1 assignments
    - i increment         : n-1 increments
    - Total: 3n - 1 ≈ O(n)
    """
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


# -----------------------------------------------------------
# Step 3: Multithreading Factorial Calculation
# -----------------------------------------------------------
def calculate_factorial_thread(n, results, index):
    """Thread worker function to calculate factorial."""
    result = factorial(n)
    results[index] = result


def run_multithreaded():
    """Calculate 50!, 100!, 200! using 3 separate threads."""
    numbers = [50, 100, 200]
    results = [None, None, None]
    threads = []

    # Record start time (first thread to start)
    start_time = time.perf_counter_ns()

    # Create 3 threads - one for each factorial
    for i, n in enumerate(numbers):
        thread = threading.Thread(
            target=calculate_factorial_thread,
            args=(n, results, i)
        )
        threads.append(thread)
        thread.start()

    # Wait for all threads to complete
    for thread in threads:
        thread.join()

    # Record end time (last thread to finish)
    end_time = time.perf_counter_ns()

    # Calculate total time
    total_time = end_time - start_time

    return total_time, results


def run_multithreaded_10_rounds():
    """Run multithreaded factorial 10 rounds and collect results."""
    print("=" * 70)
    print("MULTITHREADING: 50!, 100!, 200!")
    print("=" * 70)
    print("Using 3 separate threads - one for each factorial")
    print()

    times = []
    all_results = []

    for round_num in range(1, 11):
        total_time, results = run_multithreaded()
        times.append(total_time)
        all_results.append(results)

        print(f"  Round {round_num:2d}: T = {total_time:,} nanoseconds")

    # Calculate average
    average_time = sum(times) / len(times)

    print()
    print("-" * 50)
    print("  SUMMARY - Multithreading")
    print("-" * 50)
    for i, t in enumerate(times, 1):
        print(f"  Round {i:2d}: T = {t:>15,} ns")
    print(f"  {'Average':<8}: T = {average_time:>15,.0f} ns")
    print("-" * 50)

    return times, average_time, all_results[0]


# -----------------------------------------------------------
# Step 4: Without Multithreading (Sequential)
# -----------------------------------------------------------
def run_sequential():
    """Calculate 50!, 100!, 200! sequentially (no threads)."""
    numbers = [50, 100, 200]

    start_time = time.perf_counter_ns()

    results = []
    for n in numbers:
        result = factorial(n)
        results.append(result)

    end_time = time.perf_counter_ns()

    total_time = end_time - start_time

    return total_time, results


def run_sequential_10_rounds():
    """Run sequential factorial 10 rounds and collect results."""
    print()
    print("=" * 70)
    print("SEQUENTIAL (No Multithreading): 50!, 100!, 200!")
    print("=" * 70)
    print("Calculating one after another in a single thread")
    print()

    times = []
    all_results = []

    for round_num in range(1, 11):
        total_time, results = run_sequential()
        times.append(total_time)
        all_results.append(results)

        print(f"  Round {round_num:2d}: T = {total_time:,} nanoseconds")

    # Calculate average
    average_time = sum(times) / len(times)

    print()
    print("-" * 50)
    print("  SUMMARY - Sequential")
    print("-" * 50)
    for i, t in enumerate(times, 1):
        print(f"  Round {i:2d}: T = {t:>15,} ns")
    print(f"  {'Average':<8}: T = {average_time:>15,.0f} ns")
    print("-" * 50)

    return times, average_time, all_results[0]


# -----------------------------------------------------------
# Main Program
# -----------------------------------------------------------
if __name__ == "__main__":
    print("=" * 70)
    print("QUESTION 3: CONCURRENT PROCESSING - FACTORIAL CALCULATION")
    print("=" * 70)
    print()

    # Show sample factorial results (only first time, to avoid clutter)
    print("Sample Results (from Round 1):")
    print(f"  50!  = {factorial(50)}")
    print(f"  100! = {factorial(100)}")
    print(f"  200! = {factorial(200)}")
    print()

    # Run multithreading experiment (10 rounds)
    mt_times, mt_avg, mt_results = run_multithreaded_10_rounds()

    # Run sequential experiment (10 rounds)
    seq_times, seq_avg, seq_results = run_sequential_10_rounds()

    # Final comparison
    print()
    print("=" * 70)
    print("  FINAL COMPARISON")
    print("=" * 70)
    print(f"  Multithreading Average Time: {mt_avg:>15,.0f} ns")
    print(f"  Sequential Average Time:     {seq_avg:>15,.0f} ns")
    print()

    if mt_avg < seq_avg:
        speedup = seq_avg / mt_avg
        print(f"  Multithreading is {speedup:.2f}x FASTER than Sequential")
    else:
        slowdown = mt_avg / seq_avg
        print(f"  Multithreading is {slowdown:.2f}x SLOWER than Sequential")

    print()
    print("=" * 70)
    print("  DISCUSSION")
    print("=" * 70)
    print("""
  Python's Global Interpreter Lock (GIL) prevents true parallel
  execution of threads. All threads run on a single CPU core,
  taking turns. For CPU-bound tasks like factorial calculation,
  multithreading adds overhead (thread creation, context switching)
  without providing actual parallelism. Therefore, the sequential
  approach is often faster or comparable because it avoids this
  threading overhead.

  Multithreading WOULD improve performance in I/O-bound tasks
  (e.g., downloading files, reading from disk) where threads can
  work while others wait for I/O operations to complete.
    """)
    print("=" * 70)