from menus import Menu
class Restaurant:
    def __init__(self,name):
        self.name = name
        self.employees = [] #suppose employees table
        self.menu = Menu()
        #add employee
        def add_employee(self, employee):
            self.employees.append(employee)
        
        #view employee
        def view_employee(self):
            print("Employees: ")
            for emp in self.employees:
                print(emp.name)
