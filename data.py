import pandas as pd

print("==== DATAFRAME =====")

n = int(input("Enter number of students: "))

data = []

for i in range(n):
    name = input("Enter name: ")
    mark = int(input("Enter mark: "))
    age = int(input("Enter age: "))

    data.append([name, mark, age])

df = pd.DataFrame(data, columns=["Name", "Mark", "Age"])

while True:
    print("\n1. Display")
    print("2. Head")
    print("3. Tail")
    print("4. Add Column")
    print("5. Delete Column")
    print("6. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        print(df)

    elif ch == 2:
        print(df.head())

    elif ch == 3:
        print(df.tail())

    elif ch == 4:
        col = input("Enter column name: ")
        df[col] = input("Enter same value for all students: ")
        print(df)

    elif ch == 5:
        col = input("Enter column to delete: ")

        if col in df.columns:
            df = df.drop(columns=[col])
            print(df)
        else:
            print("Column not found")

    elif ch == 6:
        print("Program ended")
        break

    else:
        print("Invalid choice")
