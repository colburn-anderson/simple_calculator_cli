import basic_calculator
import stats_calculator

def print_intro_menu():

    print("Welcome to the calculator.")
    print("1. Basic Calculator")
    print("2. Statistics Calculator")
    print("q. Quit")


def main():
    while True:
        print_intro_menu()
        choice = input("Choose which calculator you want to use: ").strip().lower()

        if choice == "q":
            print("Goodbye ") 
            break

        if choice == "1":
            basic_calculator.run_basic_calculator()

        if choice == "2":
            stats_calculator.run_stats_calculator()


        else:
            print("Invalid choice ")
            continue

if __name__ == "__main__":
    main()

                
