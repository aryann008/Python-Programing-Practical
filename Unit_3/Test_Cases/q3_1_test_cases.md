# Test Cases - Q3.1: Multi-Account Banking Application

**Program:** `q3_1_banking.py`  |  **Unit:** 3

| ID | Test Description | Input (one value per line) | Expected Result | Status |
|----|------------------|----------------------------|-----------------|--------|
| T1 | Create account and deposit | 1<br>12345678<br>Asha<br>5000<br>2<br>12345678<br>500<br>5<br>12345678<br>0 | Output contains `Account created.`<br>Output contains `Balance: 5,500.00` | PASS |
| T2 | Overdraft protection | 1<br>12345678<br>Asha<br>100<br>3<br>12345678<br>500<br>0 | Output contains `Insufficient funds (overdraft protection)` | PASS |
| T3 | Invalid account number (static method) | 1<br>123<br>X<br>0<br>0 | Output contains `Account number must be exactly 8 digits` | PASS |
| T4 | Transfer between accounts | 1<br>12345678<br>Asha<br>1000<br>1<br>87654321<br>Ben<br>1000<br>4<br>12345678<br>87654321<br>300<br>5<br>12345678<br>5<br>87654321<br>0 | Output contains `Transferred.`<br>Output contains `Balance: 700.00`<br>Output contains `Balance: 1,300.00` | PASS |
| T5 | Class method changes interest rate | 1<br>12345678<br>Asha<br>1000<br>7<br>10<br>8<br>5<br>12345678<br>0 | Output contains `Rate updated.`<br>Output contains `Balance: 1,100.00` | PASS |

Run all automated tests from the repository root with `python run_tests.py`.
