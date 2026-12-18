# Q3.1 - Multi-Account Banking Application

**Name:** Your Name | **Roll No:** Your RollNo | **Unit:** 3 (Object-Oriented Programming)

**Topic:** Classes, Constructors, Encapsulation & Class Variables

## 1. Aim
`BankAccount` class with private balance, protected account number, history, class variables, class/static methods and an interactive menu.

## 2. Concepts Used
- Constructor `__init__`
- Private `__balance`, protected `_acc_no`
- Class variables `total_accounts`, `interest_rate`
- `@classmethod` and `@staticmethod`
- `@property` getters and overdraft protection

## 3. Algorithm / Flow
1. Start
2. Show menu and read choice
3. Which option ?
4. Create / deposit / withdraw / transfer
5. Valid amount and funds ?
6. Update private balance and history
7. Show / history / interest / summary
8. Choice = 0 ?
9. Print result or error message
10. Exit

![Flowchart](../Diagrams/q3_1_flowchart.png)

## 4. Files
- Source: `q3_1_banking.py`

## 5. How to Run
```bash
cd Unit_3
python q3_1_banking.py
```

## 6. Sample Output
![Output](../Screenshots/q3_1_output.png)

```text

1 Create account   2 Deposit   3 Withdraw   4 Transfer
5 Show account     6 History   7 Change interest rate
8 Apply interest   9 Bank summary   0 Exit
Choice: 1
8-digit account no: 12345678
Holder name: Asha
Opening balance: 5000
Account created.

1 Create account   2 Deposit   3 Withdraw   4 Transfer
5 Show account     6 History   7 Change interest rate
8 Apply interest   9 Bank summary   0 Exit
Choice: 2
Account no: 12345678
Amount: 500
Done.

1 Create account   2 Deposit   3 Withdraw   4 Transfer
5 Show account     6 History   7 Change interest rate
8 Apply interest   9 Bank summary   0 Exit
Choice: 5
Account no: 12345678
[12345678] Asha       Balance: 5,500.00

1 Create account   2 Deposit   3 Withdraw   4 Transfer
5 Show account     6 History   7 Change interest rate
8 Apply interest   9 Bank summary   0 Exit
Choice: 0
```

## 7. Test Cases
See [`../Test_Cases/q3_1_test_cases.md`](../Test_Cases/q3_1_test_cases.md).

## 8. Viva Questions
- **How is `__balance` made private?**  
  Python name-mangles it to `_BankAccount__balance`, so it cannot be accessed directly.
- **Difference between `@classmethod` and `@staticmethod`?**  
  A class method receives the class (`cls`); a static method receives nothing automatically.
- **What is a class variable?**  
  A variable shared by all objects, e.g. `interest_rate` and `total_accounts`.

## 9. Conclusion
The program for Q3.1 runs correctly and demonstrates: Classes, Constructors, Encapsulation & Class Variables.
