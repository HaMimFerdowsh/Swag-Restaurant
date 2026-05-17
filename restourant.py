from menu import Menu

class Resturent:
    def __init__(self, name):
        self.name = name
        self.employee = [] # eta hocche amader database
        self.menu = Menu()


    def add_employee(self, employee):
        self.employee.append(employee)

    def view_employee(self):
        print('Employee List')
        for emp in self.employee:
            print(emp.name, emp.email, emp.phone, emp.address)