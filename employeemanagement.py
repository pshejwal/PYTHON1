
class Employee:
    def __init__(self, id, name, dept, sal):
        self.id = id
        self.name = name
        self.dept = dept
        self.sal = sal

    def display(self):
        print("Employee id=", self.id)
        print("Name=", self.name)
        print("Department=", self.dept)
        print("Salary=", self.sal)


class EmployeeManagementSystem:
    def __init__(self):
        self.empList = []

    def add_emp(self, id, name, dept, sal):
        e = Employee(id, name, dept, sal)
        self.empList.append(e)
        print("Employee added successfully..!")

    def display_emp(self):
        for e in self.empList:
            e.display()

    def find_emp(self, id):
        for e in self.empList:
            if e.id == id:
                e.display()
                return

        print("Employee not found")

    def delete_emp(self, id):
        for e in self.empList:
            if e.id == id:
                self.empList.remove(e)
                print("Employee deleted successfully...!")
                return

        print("Employee not found")


def main():
    system = EmployeeManagementSystem()

    while True:
        print("\nEMPLOYEE MANAGEMENT SYSTEM")
        print("1. Add employee")
        print("2. Find employee")
        print("3. Delete employee")
        print("4. Display all employees")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice:"))

            if choice == 1:
                id = int(input("Enter employee id:"))
                name = input("Enter name:")
                dept = input("Enter department:")
                sal = float(input("Enter salary:"))

                system.add_emp(id, name, dept, sal)

            elif choice == 2:
                id = int(input("Enter employee id to find:"))
                system.find_emp(id)

            elif choice == 3:
                id = int(input("Enter employee id to delete:"))
                system.delete_emp(id)

            elif choice == 4:
                system.display_emp()

            elif choice == 5:
                print("EXITING PROGRAM")
                break

            else:
                print("Invalid choice")

        except ValueError:
            print("Please enter numeric value..!")


if __name__ == "__main__":
    main()
