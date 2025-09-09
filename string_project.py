

def string_playground():
    print("=== Welcome to String Methods Playground ===")
    text = input("Enter a sentence or paragraph: ").strip()

    while True:
        print("\n--- Menu ---")
        print("1. Show length of text")
        print("2. Convert to UPPERCASE")
        print("3. Convert to lowercase")
        print("4. Convert to Title Case")
        print("5. Count occurrences of a word")
        print("6. Find a word’s position")
        print("7. Replace a word")
        print("8. Split into words")
        print("9. Join words with a dash")
        print("10. Check start and end of text")
        print("11. Exit")

        choice = input("\nChoose an option (1-11): ")

        if choice == "1":
            print(f"Length (characters without spaces): {len(text.replace(' ', ''))}")

        elif choice == "2":
            print(text.upper())

        elif choice == "3":
            print(text.lower())

        elif choice == "4":
            print(text.title())

        elif choice == "5":
            word = input("Enter a word to count: ").lower()
            print(f"'{word}' appears {text.lower().count(word)} times")

        elif choice == "6":
            word = input("Enter a word to find: ").lower()
            position = text.lower().find(word)
            if position != -1:
                print(f"'{word}' found at position {position}")
            else:
                print(f"'{word}' not found")

        elif choice == "7":
            old = input("Word to replace: ")
            new = input("Replacement word: ")
            text = text.replace(old, new)
            print("Updated text:", text)

        elif choice == "8":
            words = text.split()
            print("Words list:", words)

        elif choice == "9":
            words = text.split()
            joined = "-".join(words)
            print("Joined with dashes:", joined)

        elif choice == "10":
            start = input("Enter start word to check: ")
            end = input("Enter end word to check: ")
            print(f"Starts with '{start}'? {text.startswith(start)}")
            print(f"Ends with '{end}'? {text.endswith(end)}")

        elif choice == "11":
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice, try again!")

# Run the app
string_playground()
