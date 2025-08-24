from multiprocessing import Pool
import time

# Function to square a number
def square_number(n):
    return n * n

if __name__ == "__main__":
    # Create a large list
    numbers = list(range(1, 1000001))  # 1 to 1 million

    print("Starting...")

    # --- Normal method (single process) ---
    start_time = time.time()
    normal_result = [square_number(n) for n in numbers]
    end_time = time.time()
    print("Normal processing time:", end_time - start_time, "seconds")

    # --- Multiprocessing method ---
    start_time = time.time()
    with Pool() as pool:  # Pool uses all CPU cores by default
        mp_result = pool.map(square_number, numbers)
    end_time = time.time()
    print("Multiprocessing time:", end_time - start_time, "seconds")

    # Show some results
    print("First 10 results (normal):", normal_result[:10])
    print("First 10 results (multiprocessing):", mp_result[:10])
