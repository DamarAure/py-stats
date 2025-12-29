# PROJECT 1: BASIC STATISTICS CALCULATOR
# Focus: Python basics + ML-style data preprocessing mindset

import math 

def calculate_statistics():
    while True:
        print("\n" + "="*45)
        print("--- ML Fundamentals: Basic Statistics Calculator ---")
        print("Type 'exit' to close the program.")

        # 1. Data Input
        raw_input = input("Enter numbers separated by spaces: ")

        # Exit Condition
        if raw_input.lower() == "exit":
            print ("Exiting...")
            break

        # Error Handling
        try: 
            # Data type conversion (strings -> float)
            # This simulates preprocessing in ML pipelines
            data  = [float(x) for x in raw_input.split()]

            # Validation: Ensure the list is not empty
            if not data:
                print ("Error: No numbers were entered.")
                continue
            
            # 2. Data Sorting 
            # Required for median calculation
            data.sort()
            n = len(data)
            print(f"\nSorted Data: {data}")

            # 3. Mean (Average)
            mean = sum(data) / n 

            # 4. Median (Middle Value)
            # Floor divison is used to locate middle index
            if n % 2 == 0:
                # If even, average the two middle values
                median = (data[n // 2 - 1] + data[n // 2]) / 2
            else:
                median = data[n // 2]

            # 5. Range (Max - Min) 
            # Measures data spread
            data_range = max(data) - min(data)

            # 6. Variance
            variance = sum((x - mean) ** 2 for x in data) / n

            # 7. Standard Deviationq
            std_deviation = math.sqrt(variance)  

            # 8.Display Results
            # Using f-strings with :.2f to format decimals for better readability
            print("-"* 45)
            print(f"Total Elements      : {n}")
            print(f"Mean (Average)      : {mean:.2f}")
            print(f"Median (Middle)     : {median:.2f}")
            print(f"Range (Spread)      : {data_range:.2f}")
            print(f"Variance            : {variance:.2f}")
            print(f"Standard Deviation  : {std_deviation:.2f}")
            print("-" * 45)

        except ValueError:
            # Handles non-numeric input 
            print("Error: Invalid input. Please enter numeric values only.")

        # Repeat Option
        again  = input("\nCalculate another set of data? (y/n): ").lower()
        if again != 'y':
            print("Exiting...")
            break # If the user presses anything other than 'y', the loop stops.

# Execute the function
if __name__ == "__main__":
    calculate_statistics()
