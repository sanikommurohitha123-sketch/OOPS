
from abc import ABC, abstractmethod
 
class Employee(ABC):
    def __init__(self, id, name, salary):
        self.id = id
        self.name = name
        self.salary = salary
 
    def show_details(self):
        print("Id:", self.id)
        print("Name:", self.name)
        print("Salary:", self.salary)
 
    @abstractmethod
    def calculate_bonus(self):
        pass
 
class FullTime(Employee):
    def __init__(self, id, name, salary, bonus_percent):
        super().__init__(id, name, salary)
        self.bonus_percent = bonus_percent
 
    def calculate_bonus(self):
        return self.salary * self.bonus_percent / 100
 
    def show_details(self):
        super().show_details()
        print("Bonus Percent:", self.bonus_percent)
        bonus = self.calculate_bonus()
        print("Bonus:", bonus)
        print("Total Salary:", self.salary + bonus)
     
 
def main():
    workers = []
    workers.append(FullTime(1, "chandana", 50000, 10))
    workers.append(FullTime(2, "yamini", 60000, 15))
    workers.append(FullTime(3, "kavya", 55000, 12))
    workers.append(FullTime(4, "navya", 70000, 20))
 
    print("Employee payroll details:")
    for emp in workers:
        emp.show_details()
        print("Bonus Amount:", emp.calculate_bonus())
        print()
 
if __name__ == "__main__":
    main()