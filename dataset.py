import pandas as pd

df = pd.read_csv("students.csv")

while True:
    print("\n--- STUDENT DATASET MENU ---")
    print("1. Display Dataset")
    print("2. Head")
    print("3. Tail")
    print("4. Describe")
    print("5. Dataset Information")
    print("6. Maximum")
    print("7. Minimum")
    print("8. Mean")
    print("9. Median")
    print("10. Mode")
    print("11. Variance")
    print("12. Standard Deviation")
    print("13. Standard Error")
    print("14. Skewness")
    print("15. Kurtosis")
    print("16. Sample")
    print("17. Drop Missing Values")
    print("18. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            print(df)

        case 2:
            print(df.head())

        case 3:
            print(df.tail())

        case 4:
            print(df.describe())

        case 5:
            df.info()

        case 6:
            print(df.max(numeric_only=True))

        case 7:
            print(df.min(numeric_only=True))

        case 8:
            print(df.mean(numeric_only=True))

        case 9:
            print(df.median(numeric_only=True))

        case 10:
            print(df.mode())

        case 11:
            print(df.var(numeric_only=True))

        case 12:
            print(df.std(numeric_only=True))

        case 13:
            print(df.sem(numeric_only=True))

        case 14:
            print(df.skew(numeric_only=True))

        case 15:
            print(df.kurt(numeric_only=True))

        case 16:
            print(df.sample())

        case 17:
            df = df.dropna()
            print("Missing values removed.")
            print(df)

        case 18:
            print("Program Ended")
            break

        case _:
            print("Invalid Choice")

    if choice != 18:
        ch = input("\nDo you want to continue? (yes/no): ")

        if ch.lower() != "yes":
            print("Program Ended")
            break
