import os

doc_path = os.path.expanduser('~/Documents')

if not os.path.exists(doc_path):
    os.makedirs(doc_path)

while True:
    print("\n--- Students Record Menu ---")
    print("1. Register Student")
    print("2. Open Student Record")
    print("3. EXIT")

    choice = input("Enter your Choice: ")  # Fixed input for choice

    if choice == "1":
        print("\n=== Register Student ===")
        student_no = input("Student No.: ")
        last_name = input("Last Name: ")
        first_name = input("First Name: ")
        middle_initial = input("Middle Initial: ")
        program = input("Program: ")
        age = input("Age: ")
        gender = input("Gender: ")
        birthday = input("Birthday: ")
        contact_no = input("Contact No.: ")

        data = [
            f"Student No.: {student_no}",
            f"Last Name: {last_name}",
            f"First Name: {first_name}",
            f"Middle Initial: {middle_initial}",
            f"Program: {program}",
            f"Age: {age}",
            f"Gender: {gender}",
            f"Birthday: {birthday}",
            f"Contact No.: {contact_no}"
        ]

        file_path = os.path.join(doc_path, student_no + ".txt")
        with open(file_path, "w") as file:
            for line in data:
                file.write(line + "\n")  # Fixed typo: "wrigte" to "write"
        print(f"\nStudent record saved to: {file_path}")

    elif choice == "2":
        student_no = input("\nEnter Student No. to open: ")
        file_path = os.path.join(doc_path, student_no + ".txt")

        try:
            with open(file_path, "r") as file:
                print("\n=== Student Record ===")
                for line in file:
                    print(line.strip())
        except FileNotFoundError:
            print("Student record not found.")

    elif choice == "3":
        print("\nGoodbye!")
        break

    else:
        print("Invalid choice, please try again.")