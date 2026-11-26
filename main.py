from datetime import date
from models import (
    Address, Project,
    Developer, DataAnalyst, ProjectManager, SeniorDeveloper
)

# Create addresses (Composition)
addr1 = Address("MG Road", "Bengaluru", "560001")
addr2 = Address("Park Street", "Kolkata", "700016")
addr3 = Address("Anna Salai", "Chennai", "600002")

# Create employees
dev = Developer("Aarav", 70000, addr1, ["Python", "JavaScript"])
analyst = DataAnalyst("Priya", 65000, addr2, ["SQL", "Power BI", "Excel"])
pm = ProjectManager("Rohan", 90000, addr3, team_size=6)
senior = SeniorDeveloper("Sneha", 100000, addr1, ["Python", "Rust", "Go"], experience=5)

# Create projects (Aggregation)
p1 = Project("AI Chatbot", 1500000, date(2027, 3, 31))
p2 = Project("Analytics Dashboard", 800000, date(2026, 12, 15))

# Assign projects
dev.assign_project(p1)
senior.assign_project(p1)
analyst.assign_project(p2)
pm.assign_project(p1)
pm.assign_project(p2)

# Show info
print("=" * 50)
print("EMPLOYEE DETAILS")
print("=" * 50)
for emp in [dev, analyst, pm, senior]:
    emp.show_info()

# Runtime Polymorphism
print("\n" + "=" * 50)
print("PAYROLL (Polymorphism)")
print("=" * 50)
total = 0
for emp in [dev, analyst, pm, senior]:
    salary = emp.calculate_salary()
    print(f"{emp.name:15} → ₹{salary:,.2f}")
    total += salary
print("-" * 30)
print(f"Total Payout    → ₹{total:,.2f}")

# Operator Overloading
print("\n" + "=" * 50)
print("OPERATOR OVERLOADING")
print("=" * 50)
print(f"Combined Budget of both projects: ₹{p1 + p2:,}")
print(f"Is AI Chatbot bigger project? {p1 > p2}")