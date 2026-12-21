from math import isfinite


def positive(prompt, number_type=float):
    while True:
        try:
            value = number_type(input(prompt))
            if value > 0 and isfinite(value):
                return value
        except (ValueError, OverflowError):
            pass
        print("Enter a positive number.")


def main():
    count = positive("Number of files: ", int)
    total = 0.0
    for index in range(1, count + 1):
        total += positive(f"File {index} size (MB): ")
    capacity = positive("Available storage (GB): ") * 1024
    speed = positive("Backup speed (Mbps): ")
    seconds = total * 8 / speed
    print(f"Total size: {total:.2f} MB")
    print(f"Estimated time: {seconds:.2f} seconds")
    if total <= capacity:
        print("The backup fits.")
    else:
        print("The backup does not fit.")
    if 0 <= capacity - total < capacity * 0.10:
        print("Warning: less than 10% of the destination remains free.")


if __name__ == "__main__":
    main()
