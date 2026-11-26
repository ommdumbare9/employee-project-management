from abc import ABC, abstractmethod
from datetime import date


# ==================== COMPOSITION ====================
class Address:
    def __init__(self, street, city, pincode):
        self.street = street
        self.city = city
        self.pincode = pincode

    def __str__(self):
        return f"{self.street}, {self.city} - {self.pincode}"


# ==================== AGGREGATION + OPERATOR OVERLOADING ====================
class Project:
    def __init__(self, name, budget, deadline):
        self.name = name
        self.budget = budget
        self.deadline = deadline
        self.employees = []          # Aggregation

    def add_employee(self, employee):
        if employee not in self.employees:
            self.employees.append(employee)

    # Operator overloading
    def __add__(self, other):
        return self.budget + other.budget

    def __gt__(self, other):
        return self.budget > other.budget

    def __str__(self):
        return f"{self.name} | Budget: ₹{self.budget:,} | Team size: {len(self.employees)}"


# ==================== ABSTRACT BASE CLASS ====================
class Employee(ABC):
    emp_count = 1000

    def __init__(self, name, base_salary, address):
        Employee.emp_count += 1
        self.emp_id = f"EMP{Employee.emp_count}"
        self.name = name
        self.base_salary = base_salary
        self.address = address       # Composition
        self.projects = []           # Aggregation

    @abstractmethod
    def calculate_salary(self):
        pass

    def assign_project(self, project):
        self.projects.append(project)
        project.add_employee(self)

    def show_info(self):
        print(f"\nID       : {self.emp_id}")
        print(f"Name     : {self.name}")
        print(f"Role     : {self.__class__.__name__}")
        print(f"Salary   : ₹{self.calculate_salary():,.2f}")
        print(f"Address  : {self.address}")
        print(f"Projects : {[p.name for p in self.projects]}")


# ==================== HIERARCHICAL INHERITANCE ====================
class Developer(Employee):
    def __init__(self, name, base_salary, address, languages):
        super().__init__(name, base_salary, address)
        self.languages = languages

    def calculate_salary(self):
        bonus = self.base_salary * 0.1 * len(self.languages)
        return self.base_salary + bonus


class DataAnalyst(Employee):
    def __init__(self, name, base_salary, address, tools):
        super().__init__(name, base_salary, address)
        self.tools = tools

    def calculate_salary(self):
        bonus = self.base_salary * 0.08 * len(self.tools)
        return self.base_salary + bonus


class ProjectManager(Employee):
    def __init__(self, name, base_salary, address, team_size):
        super().__init__(name, base_salary, address)
        self.team_size = team_size

    def calculate_salary(self):
        bonus = self.team_size * 2000
        return self.base_salary + bonus


# ==================== MULTILEVEL INHERITANCE ====================
class SeniorDeveloper(Developer):
    def __init__(self, name, base_salary, address, languages, experience):
        super().__init__(name, base_salary, address, languages)
        self.experience = experience

    def calculate_salary(self):
        # Reuse parent calculation + extra senior bonus
        base = super().calculate_salary()
        senior_bonus = self.base_salary * 0.15
        return base + senior_bonus