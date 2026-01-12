def print_menu():
    print("This is the stats calculator ")
    print("1. Mean ")
    print("2. Standard deviation ")
    print("3. Exponential !")
    print("4. nPr")
    print("5. nCr")
    print("6. Normal CDF ")
    print("7. Normal PDF")
    print("8. Inverse Norm")
    print("9. Binomial CDF ")
    print("q. Quit ")

def main():
    while True:
        print_menu()
        choice = input("Which operation would you like to perform? ").strip().lower()

        if choice == "q":
            print("Goodbye ")
            break

        if choice not in {"1", "2", "3", "4", "5", "6", "7", "8", "9"}:
            print("Invalid choice, please try again... ")
            continue

        if choice == "1":
            print("Mean coming soon")


def run_stats_calculator():
    main()

if __name__ == "__main__":
    try: 
        run_stats_calculator()
    except KeyboardInterrupt:
        print("\nThe program was interupted, Goodbye")

