shopping_list = []

while True:
    print("\n--- Shopping List Manager ---")
    print("1. Add item")
    print("2. Remove item")
    print("3. View list")
    print("4. Sort list")
    print("5. Exit")

    choice = input("Choose (1-5): ")

    if choice == "1":
        item = input("Enter item to add: ")
        shopping_list.append(item)
        print(f"{item} added ")

    elif choice == "2":
        item = input("Enter item to remove: ")
        if item in shopping_list:
            shopping_list.remove(item)
            print(f"{item} removed ")
        else:
            print(f"{item} not found ")

    elif choice == "3":
        print("Your shopping list:", shopping_list)

    elif choice == "4":
        shopping_list.sort()
        print("Sorted list:", shopping_list)

    elif choice == "5":
        print("Goodbye")
        break

    else:
        print("Invalid choice, try again!")
