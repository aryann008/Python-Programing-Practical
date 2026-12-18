# Test Cases - Q4.1: Multi-File Log Analyzer & Report Generator

**Program:** `q4_1_log_analyzer.py`  |  **Unit:** 4

| ID | Test Description | Input (one value per line) | Expected Result | Status |
|----|------------------|----------------------------|-----------------|--------|
| T1 | Report counts | *(no input needed)* | Output contains `Total lines      : 25`<br>Output contains `Severity counts:`<br>Output contains `Top 5 frequent words:`<br>File `server.log` is created<br>File `report.txt` is created | PASS |
| T2 | Audit file is created | *(no input needed)* | Output contains `Files written: server.log, report.txt, audit.txt`<br>File `audit.txt` is created | PASS |

Run all automated tests from the repository root with `python run_tests.py`.
