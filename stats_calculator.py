from dataset_loader import CSVDataSet
from stats_operations import DescriptiveStats

DATASET_PATH = "dataset/sample_numbers.csv" 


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

    dataset_cache = None


    while True:
        print_menu()
        choice = input("Which operation would you like to perform? ").strip().lower()

        if choice == "q":
            print("Goodbye ")
            break

        if choice not in {"1", "2", "3", "4", "5", "6", "7", "8", "9"}:
            print("Invalid choice, please try again... ")
            continue

        if choice in {"1", "2"}:
            if dataset_cache is None:
                try:
                    dataset_cache = CSVDataSet.from_csv(DATASET_PATH)
                    print(" Loaded the dataset")

                except Exception as e:
                    print(f"\n Error loading dataset: {e}\n" )
                    continue


        if choice == "1":
            mean_value = DescriptiveStats.mean(dataset_cache.values)
            print(f"\nMean: {mean_value} \n")



def run_stats_calculator():
    main()

if __name__ == "__main__":
    try: 
        run_stats_calculator()
    except KeyboardInterrupt:
        print("\nThe program was interupted, Goodbye")

