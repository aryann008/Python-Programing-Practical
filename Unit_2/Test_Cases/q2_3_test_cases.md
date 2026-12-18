# Test Cases - Q2.3: Fault-Tolerant Scientific Calculator & Logger

**Program:** `q2_3_scientific_calculator.py`  |  **Unit:** 2

| ID | Test Description | Input (one value per line) | Expected Result | Status |
|----|------------------|----------------------------|-----------------|--------|
| T1 | Addition is logged | add<br>5<br>3<br>quit | Output contains `Result = 8.0`<br>Output contains `operations logged so far: 1`<br>Output contains `1. add(5.0, 3.0) = 8.0` | PASS |
| T2 | Division by zero handled | div<br>5<br>0<br>quit | Output contains `ZeroDivisionError: cannot divide by zero` | PASS |
| T3 | Custom exception for negative sqrt | sqrt<br>-4<br>quit | Output contains `NegativeSqrtError: Cannot take sqrt of a negative number` | PASS |
| T4 | Unknown operation | foo<br>quit | Output contains `ValueError: Unknown operation 'foo'` | PASS |
| T5 | Overflow handled | pow<br>10<br>1000<br>quit | Output contains `OverflowError: result too large` | PASS |
| T6 | Power and trig | pow<br>2<br>10<br>sin<br>90<br><br>quit | Output contains `Result = 1024.0`<br>Output contains `Result = 1.0` | PASS |

Run all automated tests from the repository root with `python run_tests.py`.
