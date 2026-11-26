# Employee Project Management System

A Python OOP project that demonstrates **Inheritance, Polymorphism, Composition and Aggregation**.

## Features
- Different employee types (Manager, Developer, etc.) inheriting from a base `Employee` class
- Polymorphic methods such as salary calculation
- Projects composed of tasks (composition)
- Employees assigned to projects (aggregation)

## OOP Concepts Used
| Concept | Where it is used |
|---------|------------------|
| Inheritance | `Manager`, `Developer` extend `Employee` |
| Polymorphism | Overridden methods in child classes |
| Composition | `Project` owns its `Task` objects |
| Aggregation | `Project` holds references to `Employee` objects |

## Project Structure
```
employee-project-management/
├── main.py      # Entry point / demo
├── models.py    # Class definitions
└── README.md
```

## How to Run
```bash
git clone https://github.com/ommdumbare9/employee-project-management.git
cd employee-project-management
python main.py
```

## Sample Output
```
==================================================
EMPLOYEE DETAILS
==================================================

ID       : EMP1001
Name     : Aarav
Role     : Developer
Salary   : ₹84,000.00
Address  : MG Road, Bengaluru - 560001
Projects : ['AI Chatbot']

ID       : EMP1002
Name     : Priya
Role     : DataAnalyst
Salary   : ₹80,600.00
Address  : Park Street, Kolkata - 700016
Projects : ['Analytics Dashboard']

ID       : EMP1003
Name     : Rohan
Role     : ProjectManager
Salary   : ₹102,000.00
Address  : Anna Salai, Chennai - 600002
Projects : ['AI Chatbot', 'Analytics Dashboard']

ID       : EMP1004
Name     : Sneha
Role     : SeniorDeveloper
Salary   : ₹145,000.00
Address  : MG Road, Bengaluru - 560001
Projects : ['AI Chatbot']

==================================================
PAYROLL (Polymorphism)
==================================================
Aarav           → ₹84,000.00
Priya           → ₹80,600.00
Rohan           → ₹102,000.00
Sneha           → ₹145,000.00
------------------------------
Total Payout    → ₹411,600.00

==================================================
OPERATOR OVERLOADING
==================================================
Combined Budget of both projects: ₹2,300,000
Is AI Chatbot bigger project? True
```

## Future Improvements
- CLI menu
- Save data to JSON / SQLite
- Unit tests with pytest

## Author
Om Dumbare