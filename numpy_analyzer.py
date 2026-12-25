
import numpy as np


# Display the main menu
def main_menu():
    print("\n========== NUMPY ARRAY ANALYZER ==========")
    print("1. Create a Numpy Array")
    print("2. Perform Mathematical Operations")
    print("3. Combine or Split Arrays")
    print("4. Search, Sort, or Filter Arrays")
    print("5. Compute Aggregates and Statistics")
    print("6. Exit")
    print("===========================================")


# Get array elements from the user
def get_elements(size):
    while True:
        try:
            elements = input(
                f"Enter {size} elements separated by spaces: "
            ).split()

            if len(elements) != size:
                print(f"Please enter exactly {size} elements.")
                continue

            return [float(x) for x in elements]

        except ValueError:
            print("Invalid input! Enter numeric values only.")


# Create a NumPy array
def create_array():
    print("\nSelect the type of array to create:")
    print("1. 1D Array")
    print("2. 2D Array")
    print("3. 3D Array")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            n = int(input("Enter the number of elements: "))
            if n <= 0:
                print("Size must be positive.")
                return None

            arr = np.array(get_elements(n))

        elif choice == 2:
            rows = int(input("Enter the number of rows: "))
            cols = int(input("Enter the number of columns: "))

            if rows <= 0 or cols <= 0:
                print("Dimensions must be positive.")
                return None

            arr = np.array(
                get_elements(rows * cols)
            ).reshape(rows, cols)

        elif choice == 3:
            layers = int(input("Enter the number of layers: "))
            rows = int(input("Enter the number of rows: "))
            cols = int(input("Enter the number of columns: "))

            if min(layers, rows, cols) <= 0:
                print("Dimensions must be positive.")
                return None

            arr = np.array(
                get_elements(layers * rows * cols)
            ).reshape(layers, rows, cols)

        else:
            print("Invalid choice!")
            return None

        print("\nArray created successfully:")
        print(arr)
        return arr

    except ValueError:
        print("Invalid input! Please enter valid numbers.")
        return None


# Indexing and slicing
def indexing_slicing(arr):
    while True:
        print("\nChoose an operation:")
        print("1. Indexing")
        print("2. Slicing")
        print("3. Go Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                indices = input(
                    f"Enter {arr.ndim} index value(s), separated by commas: "
                )
                index = tuple(int(x.strip()) for x in indices.split(","))

                if len(index) != arr.ndim:
                    print("Incorrect number of indices.")
                    continue

                print("Selected Element:", arr[index])

            except (ValueError, IndexError):
                print("Invalid index!")

        elif choice == "2":
            try:
                slices = []

                for axis in range(arr.ndim):
                    value = input(
                        f"Enter range for dimension {axis + 1} (start:end): "
                    )
                    start, end = value.split(":")
                    slices.append(
                        slice(
                            int(start) if start.strip() else None,
                            int(end) if end.strip() else None
                        )
                    )

                print("\nSliced Array:")
                print(arr[tuple(slices)])

            except (ValueError, IndexError):
                print("Invalid slicing range!")

        elif choice == "3":
            break

        else:
            print("Invalid choice!")


# Mathematical operations
def mathematical_operations(arr):
    print("\nChoose a mathematical operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = input("Enter your choice: ")

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice!")
        return

    print(f"\nEnter the elements of another array ({arr.size} elements).")
    elements = get_elements(arr.size)

    second_arr = np.array(elements).reshape(arr.shape)

    print("\nOriginal Array:")
    print(arr)

    print("\nSecond Array:")
    print(second_arr)

    try:
        if choice == "1":
            result = arr + second_arr
            operation = "Addition"

        elif choice == "2":
            result = arr - second_arr
            operation = "Subtraction"

        elif choice == "3":
            result = arr * second_arr
            operation = "Multiplication"

        else:
            if np.any(second_arr == 0):
                print("Error: Division by zero is not allowed.")
                return

            result = arr / second_arr
            operation = "Division"

        print(f"\nResult of {operation}:")
        print(result)

    except Exception as e:
        print("Operation failed:", e)


# Combine or split arrays
def combine_split_arrays(arr):
    while True:
        print("\nChoose an option:")
        print("1. Combine Arrays")
        print("2. Split Array")
        print("3. Go Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                print(
                    f"\nEnter {arr.size} elements of another array:"
                )

                elements = get_elements(arr.size)
                second_arr = np.array(elements).reshape(arr.shape)

                print("\nOriginal Array:")
                print(arr)

                print("\nSecond Array:")
                print(second_arr)

                if arr.ndim == 1:
                    result = np.concatenate((arr, second_arr))

                else:
                    result = np.concatenate(
                        (arr, second_arr), axis=0
                    )

                print("\nCombined Array (Vertical Stack):")
                print(result)

            except ValueError as e:
                print("Error:", e)

        elif choice == "2":
            try:
                parts = int(
                    input("Enter the number of parts to split: ")
                )

                if parts <= 0 or parts > arr.shape[0]:
                    print("Invalid number of parts!")
                    continue

                result = np.array_split(arr, parts, axis=0)

                print("\nSplit Arrays:")
                for i, part in enumerate(result, start=1):
                    print(f"\nPart {i}:")
                    print(part)

            except ValueError:
                print("Enter a valid number!")

        elif choice == "3":
            break

        else:
            print("Invalid choice!")


# Search, sort, and filter arrays
def search_sort_filter(arr):
    while True:
        print("\nChoose an option:")
        print("1. Search a value")
        print("2. Sort the array")
        print("3. Filter values")
        print("4. Go Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                value = float(input("Enter the value to search: "))
                positions = np.argwhere(arr == value)

                if len(positions) > 0:
                    print(f"\nValue {value} found at:")
                    print(positions)
                else:
                    print("\nValue not found!")

            except ValueError:
                print("Enter a valid numeric value!")

        elif choice == "2":
            print("\nOriginal Array:")
            print(arr)

            if arr.ndim == 1:
                sorted_arr = np.sort(arr)
            else:
                sorted_arr = np.sort(arr, axis=-1)

            print("\nSorted Array:")
            print(sorted_arr)
            print("(Sorting applied row-wise along the last axis.)")

        elif choice == "3":
            try:
                print("\nFilter options:")
                print("1. Greater than")
                print("2. Less than")
                print("3. Equal to")

                option = input("Enter your choice: ")
                value = float(input("Enter the filter value: "))

                if option == "1":
                    result = arr[arr > value]

                elif option == "2":
                    result = arr[arr < value]

                elif option == "3":
                    result = arr[arr == value]

                else:
                    print("Invalid choice!")
                    continue

                print("\nFiltered Array:")
                print(result)

            except ValueError:
                print("Enter a valid numeric value!")

        elif choice == "4":
            break

        else:
            print("Invalid choice!")


# Aggregates and statistics
def aggregates_statistics(arr):
    while True:
        print("\nChoose an aggregate/statistical operation:")
        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Go Back")

        choice = input("Enter your choice: ")

        if choice == "1":
            result = np.sum(arr)
            name = "Sum"

        elif choice == "2":
            result = np.mean(arr)
            name = "Mean"

        elif choice == "3":
            result = np.median(arr)
            name = "Median"

        elif choice == "4":
            result = np.std(arr)
            name = "Standard Deviation"

        elif choice == "5":
            result = np.var(arr)
            name = "Variance"

        elif choice == "6":
            break

        else:
            print("Invalid choice!")
            continue

        print("\nOriginal Array:")
        print(arr)

        print(f"\n{name} of Array: {result}")


# Main program
def main():
    arr = None

    print("Welcome to the NumPy Analyzer!")

    while True:
        main_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            arr = create_array()

            if arr is not None:
                indexing_slicing(arr)

        elif choice == "2":
            if arr is None:
                print("\nPlease create an array first!")
            else:
                mathematical_operations(arr)

        elif choice == "3":
            if arr is None:
                print("\nPlease create an array first!")
            else:
                combine_split_arrays(arr)

        elif choice == "4":
            if arr is None:
                print("\nPlease create an array first!")
            else:
                search_sort_filter(arr)

        elif choice == "5":
            if arr is None:
                print("\nPlease create an array first!")
            else:
                aggregates_statistics(arr)

        elif choice == "6":
            print("\nThank you for using the NumPy Analyzer!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice! Please select 1 to 6.")


# Run the program
if __name__ == "__main__":
    main()
