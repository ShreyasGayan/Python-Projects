import sys

class Employee:
    count = 0
    def __init__(self, emp_number, name, dept, basic, da, hra):
        if basic<0 or da<0 or hra<0:
            print("Either of Basic, DA or HRA are negative.")
            sys.exit(1)
        self.emp_num = emp_number
        self.name = name
        self.dept = dept
        self.basic = basic
        self.da = da
        self.hra = hra
        Employee.count += 1

    def salary(self):
        return(self.basic+self.da+self.hra)

    def __str__(self):
        return(
            f"""Employee Name: {self.name},
Department = {self.dept},
Salary = {self.salary},
Employee Number = {self.emp_num}"""
        )

    def __del__(self):
        Employee.count -= 1

E1 = Employee(123, "Shreyas", "CS", 10000, 50000, 791937)
print(E1.salary())
print(E1)