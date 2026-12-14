
class Employee:

    company = "EPAM"
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    # Instance method
    def display_details(self):
        print(self.name, self.salary)

    # Class method
    @classmethod
    def display_company(cls):
        print(cls.company)

    # Static method
    @staticmethod
    def is_valid_salary(salary):
        return salary > 0


emp1 = Employee("Varsha", 50000)

emp1.display_details()

Employee.display_company()

print(Employee.is_valid_salary(50000))

print(Employee.employee_count)