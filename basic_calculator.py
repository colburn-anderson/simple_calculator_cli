def print_menu():
    print("Simple Calculator Menu ")
    print("1: Add")
    print("2: Subtract")
    print("3: Multiply")
    print("4: Divide")
    print("5: Mod")
    print("q: Quit")

def get_numbers():
    while True:

        raw = input("Enter numbers separated by spaces: ").strip()

        if raw == "":
            print("Enter at least 1 number: ")
            continue
        parts = raw.split()
        
        try: 
            numbers = [float(x) for x in parts]
        except ValueError:
            print("Invalid input. Enter numbers only")
            continue
        
        if len(parts) < 2:
            print("You need at least 2 numbers to do math!")
            continue

        return numbers
    
def get_two_numbers():
    while True:
        raw = input("Enter two numbers separated by spaces: ").strip()
        parts = raw.split()

        if len(parts) != 2:
            print("This operation only works with exactly 2 numbers")
            continue

        try:
            a = float(parts[0])
            b = float(parts[1])
        except ValueError:
            print("Enter Numeric values only")
            continue
        return a, b


def run_basic_calculator():
    main()

def main():
    while True:
        print_menu()
        choice = input("Enter Choice \n").strip().lower()

        if choice == "q":
            print("Goodbye")
            break

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Invalid choice. Try again.")
            continue
        

        if choice == "1":
            nums = get_numbers()
            print(sum(nums))
        
        if choice == "2":
            nums = get_numbers()
            result = nums[0]
            for n in nums[1:]:
                result -= n
            print("Result:", result)    

        
        if choice == "3":
            nums = get_numbers()
            result = nums[0]
            for n in nums[1:]:
                result *= n
            print("Result:", result)    

        if choice == "4":
            a, b = get_two_numbers()
            if b == 0:
                print("You cant divide by 0")
            else:
                print (a / b)  

        if choice == "5":
            a, b = get_two_numbers()

            if b == 0:
                print("You cant Mod by 0")
            else:
                print(a % b)        

        input("Press enter to return to the main menu.")    
        

if __name__ == "__main__":
    try: 
        run_basic_calculator()   
    except KeyboardInterrupt:
        print("\nProgram Interrupted, Goodbye")        

