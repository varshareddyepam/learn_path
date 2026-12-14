#debug_pdb


def calculate_salary(basic_salary, bonus, deductions):

    total_salary = basic_salary + bonus

    breakpoint()  # Execution pauses here

    final_salary = total_salary - deductions

    return final_salary


salary = calculate_salary(30000, 5000, 2000)

print("Final Salary:", salary)
