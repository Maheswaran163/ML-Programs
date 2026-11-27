mydict = {
    "name": "Mahes",
    "age": 21,
    "mark": 98
}

print("Original Dictionary:", mydict)

while True:
    print("\n1. Add")
    print("2. Display")
    print("3. Update")
    print("4. Delete")
    print("5. Search")
    print("6. Keys")
    print("7. Values")
    print("8. Length")
    print("9. Clear")
    print("10. Exit")

    choice = int(input("Enter your choice: "))

    match choice:

        case 1:
            key = input("Enter key: ")
            value = input("Enter value: ")
            mydict[key] = value
            print("Dictionary:", mydict)

        case 2:
            print("Dictionary:", mydict)

        case 3:
            key = input("Enter key: ")
            value = input("Enter new value: ")

            if key in mydict:
                mydict[key] = value
                print("Dictionary:", mydict)
            else:
                print("Key not found")

        case 4:
            key = input("Enter key to delete: ")

            if key in mydict:
                del mydict[key]
                print("Dictionary:", mydict)
            else:
                print("Key not found")

        case 5:
            key = input("Enter key to search: ")

            if key in mydict:
                print("Key found")
            else:
                print("Key not found")

        case 6:
            print("Keys:", mydict.keys())

        case 7:
            print("Values:", mydict.values())

        case 8:
            print("Length:", len(mydict))

        case 9:
            mydict.clear()
            print("Dictionary cleared")

        case 10:
            print("Program exited")
            break

        case _:
            print("Invalid choice")
