# Python-Programing-Practical
# Python Programming Practical

Name: vikash kumar
erp id: Ru-25-11598

Unit-wise practical programs (any 2 per unit = 10 programs, 10 marks) with documentation, flowcharts, output screenshots and test cases.

## Questions Attempted

| Unit | Topic | Questions Attempted |
|------|-------|---------------------|
| [Unit 1](Unit_1/) | Python Fundamentals, Strings & Tuples | 1.2, 1.3 |
| [Unit 2](Unit_2/) | Collections, Modules & Functions | 2.1, 2.3 |
| [Unit 3](Unit_3/) | Object-Oriented Programming | 3.1, 3.2 |
| [Unit 4](Unit_4/) | File Handling & NumPy | 4.1, 4.2 |
| [Unit 5](Unit_5/) | Pandas & Matplotlib | 5.2, 5.3 |

## Repository Structure
```text
Python-Practical-YourName-RollNo/
├── README.md
├── requirements.txt
├── package.json        (npm shortcut scripts only)
├── run_tests.py        (automated test runner)
├── test_cases.json
├── Unit_1 ... Unit_5/
│   ├── README.md
│   ├── *.py                (source code + generated data files)
│   ├── Documentation/      (aim, algorithm, output, viva)
│   ├── Screenshots/        (terminal output screenshots)
│   ├── Diagrams/           (flowcharts: .png and Mermaid .mmd)
│   └── Test_Cases/         (test case tables)
```

## Setup
```bash
pip install -r requirements.txt
```

## Run a Program
```bash
cd Unit_3
python q3_1_banking.py
```

With Node.js installed you can also use the shortcuts in `package.json`, e.g. `npm run q3_1`.

## Run All Tests
```bash
python run_tests.py
```

Requires Python 3.9+. The test run regenerates output files and appends a line to `Unit_4/audit.txt`.
