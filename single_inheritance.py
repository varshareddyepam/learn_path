
# Parent class
class Employee:

    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    def display_details(self):
        print("Employee Name:", self.name)
        print("Employee ID:", self.employee_id)


# Child class inherits from Employee
class Developer(Employee):

    def __init__(self, name, employee_id, programming_language):
        super().__init__(name, employee_id)
        self.programming_language = programming_language

    def display_skill(self):
        print("Programming Language:", self.programming_language)


# Create child class object
dev = Developer("Varsha", 101, "Python")

# Access parent class method
dev.display_details()

# Access child class method
dev.display_skill()
