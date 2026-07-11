from planner import (
    add_subject,
    view_subjects,
    delete_subject,
    save_subjects,
    load_subjects
)

print("=" * 40)
print("      SMART STUDY PLANNER")
print("=" * 40)

print("\nWelcome!")

subjects = load_subjects()

while True:
    print("\nMenu")
    print("1. Add a subject")
    print("2. View subjects")
    print("3. Delete a subject")
    print("4. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        add_subject(subjects)
        save_subjects(subjects)

    elif choice == "2":
        view_subjects(subjects)

    elif choice == "3":
        delete_subject(subjects)
        save_subjects(subjects)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Try again.")



