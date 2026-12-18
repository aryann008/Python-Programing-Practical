# Test Cases - Q1.3: Immutable Student Gradebook Analytics

**Program:** `q1_3_gradebook.py`  |  **Unit:** 1

| ID | Test Description | Input (one value per line) | Expected Result | Status |
|----|------------------|----------------------------|-----------------|--------|
| T1 | Three students, mixed results | 3<br>1<br>Asha<br>90<br>85<br>95<br>88<br>2<br>Ben<br>60<br>55<br>70<br>45<br>3<br>Cara<br>35<br>80<br>75<br>66 | Output contains `Asha (89.50%)`<br>Output contains `Lowest scorer   : Ben (57.50%)`<br>Output contains `Passed all subjects: 2 of 3`<br>Output contains `('Asha', 'Cara', 'Ben')` | PASS |
| T2 | Single perfect student | 1<br>1<br>Zed<br>100<br>100<br>100<br>100 | Output contains `Zed (100.00%)`<br>Output contains `Passed all subjects: 1 of 1` | PASS |
| T3 | One student fails everything | 2<br>1<br>A<br>30<br>30<br>30<br>30<br>2<br>B<br>80<br>80<br>80<br>80 | Output contains `Lowest scorer   : A (30.00%)`<br>Output contains `Passed all subjects: 1 of 2`<br>Output contains `('B', 'A')` | PASS |

Run all automated tests from the repository root with `python run_tests.py`.
