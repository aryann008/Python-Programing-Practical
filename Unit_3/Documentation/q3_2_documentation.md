# Q3.2 - University Employee & Payroll System

**Name:** Your Name | **Roll No:** Your RollNo | **Unit:** 3 (Object-Oriented Programming)

**Topic:** Inheritance, Method Overriding & Polymorphism

## 1. Aim
Base class `Employee` with `FullTimeEmployee`, `PartTimeEmployee` and `Intern` subclasses and a polymorphic payroll report.

## 2. Concepts Used
- Inheritance and `super()`
- Method overriding of `calculate_salary()`
- Polymorphism (one loop, many behaviours)
- List holding mixed objects
- Formatted report with totals

## 3. Algorithm / Flow
1. Start
2. Define Employee base class
3. Define FullTime, PartTime, Intern subclasses
4. Create mixed list of employee objects
5. For each employee
6. Call calculate_salary() (overridden)
7. Add to total expenditure
8. Print payroll report
9. End

![Flowchart](../Diagrams/q3_2_flowchart.png)

## 4. Files
- Source: `q3_2_payroll.py`

## 5. How to Run
```bash
cd Unit_3
python q3_2_payroll.py
```

## 6. Sample Output
![Output](../Screenshots/q3_2_output.png)

```text
======================================================================
                        MONTHLY PAYROLL REPORT                        
======================================================================
ID    Name          Dept        Type                    Salary
----------------------------------------------------------------------
1     Dr. Sharma    Physics     FullTimeEmployee     83,000.00
2     Prof. Verma   CS          FullTimeEmployee    110,750.00
3     Anita Roy     Maths       PartTimeEmployee     48,000.00
4     Rahul Das     English     PartTimeEmployee     29,250.00
5     Neha Singh    CS          Intern               10,800.00
6     Amit Kumar    Admin       Intern                7,500.00
----------------------------------------------------------------------
TOTAL EXPENDITURE                                           289,300.00
```

## 7. Test Cases
See [`../Test_Cases/q3_2_test_cases.md`](../Test_Cases/q3_2_test_cases.md).

## 8. Viva Questions
- **What is polymorphism here?**  
  The same call `e.calculate_salary()` runs different code depending on the object type.
- **What does `super().__init__()` do?**  
  Calls the parent constructor to initialise inherited attributes.
- **What is method overriding?**  
  A subclass redefines a method of its parent class.

## 9. Conclusion
The program for Q3.2 runs correctly and demonstrates: Inheritance, Method Overriding & Polymorphism.
