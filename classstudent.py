
class student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll number:", self.roll)
        print("Marks:", self.marks)


class studentManagementSystem:
    def __init__(self):
        self.studentlist = []

    def add_Student(self, name, roll_no, marks):
        s = student(name, roll_no, marks)
        self.studentlist.append(s)
        print("Student added successfully!")

    def display_student(self):
        for s in self.studentlist:
            s.display()

    def find_student(self, roll):
        for s in self.studentlist:
            if s.roll == roll:
                s.display()
                return
        print("Student not found")

    def delete_student(self, roll):
        for s in self.studentlist:
            if s.roll == roll:
                self.studentlist.remove(s)
                print("Student deleted successfully!")
                return
        print("Student not found")


def main():
    system = studentManagementSystem()

    while True:
        print("\n....Student Management System.....")
        print("1.Add student")
        print("2.Find student")
        print("3.Delete student")
        print("4.Exit")

        try:
            choice = int(input("Enter your choice="))

            if choice == 1:
                name = input("Enter student name:")
                roll = int(input("Enter roll no:"))
                marks = float(input("Enter marks:"))

                system.add_Student(name, roll, marks)

            elif choice == 2:
                roll = int(input("Enter roll no to find:"))
                system.find_student(roll)

            elif choice == 3:
                roll = int(input("Enter roll no to delete:"))
                system.delete_student(roll)

            elif choice == 4:
                print("EXITING PROGRAM...")
                break

            else:
                print("Invalid choice! Try again")

        except ValueError:
            print("Please enter numeric value..!")


if __name__ == "__main__":
    main()
