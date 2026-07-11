import json


def add_subject(subjects):
    subject = input("Enter subject name: ")
    subjects.append(subject)
    print(subject, "has been added successfully!")


def view_subjects(subjects):
    if len(subjects) == 0:
        print("No subjects added yet.")
    else:
        print("\nYour subjects:")
        for subject in subjects:
            print("-", subject)


def delete_subject(subjects):
    if len(subjects) == 0:
        print("No subjects to delete.")
    else:
        print("\nSubjects:")
        for i, subject in enumerate(subjects, start=1):
            print(f"{i}. {subject}")

        number = int(input("Enter the subject number to delete: "))

        if 1 <= number <= len(subjects):
            deleted = subjects.pop(number - 1)
            print(deleted, "has been deleted.")
        else:
            print("Invalid number.")


def save_subjects(subjects):
    with open("data.json", "w") as file:
        json.dump(subjects, file, indent=4)


def load_subjects():
    try:
        with open("data.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []