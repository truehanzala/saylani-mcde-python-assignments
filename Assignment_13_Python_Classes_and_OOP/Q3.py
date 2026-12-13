"""Q3. Employee Roles - Inheritance (Beginner)"""


class Employee:
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def display_details(self):
        return f"ID: {self.employee_id} | Name: {self.name}"


class Developer(Employee):
    def __init__(self, name, employee_id, programming_language):
        super().__init__(name, employee_id)
        self.programming_language = programming_language

    def display_details(self):
        return f"[Developer] {super().display_details()} | Language: {self.programming_language}"


class Manager(Employee):
    def __init__(self, name, employee_id, team_size):
        super().__init__(name, employee_id)
        self.team_size = team_size

    def display_details(self):
        return f"[Manager] {super().display_details()} | Team size: {self.team_size}"


if __name__ == "__main__":
    emp = Employee("Usman", "E100")
    dev = Developer("Ali", "E101", "Python")
    mgr = Manager("Sara", "E102", 8)
    print(emp.display_details())
    print(dev.display_details())
    print(mgr.display_details())
