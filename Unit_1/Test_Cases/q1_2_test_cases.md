# Test Cases - Q1.2: Text Forensics & Password Policy Auditor

**Program:** `q1_2_text_forensics.py`  |  **Unit:** 1

| ID | Test Description | Input (one value per line) | Expected Result | Status |
|----|------------------|----------------------------|-----------------|--------|
| T1 | Strong password and masking | Madam saw a racecar at noon. Mail me at rahul.k@gmail.com or call 9876543210.<br>My@Pass#2026 | Output contains `Strength score: 5/5`<br>Output contains `r******@gmail.com`<br>Output contains `******3210`<br>Output contains `'Madam'` | PASS |
| T2 | Very weak password | hello world<br>abc | Output contains `Strength score: 1/5`<br>Output contains `Very Weak` | PASS |
| T3 | Password with space fails two rules | Wow! Level up.<br>password 123 | Output contains `Strength score: 2/5`<br>Output contains `[FAIL] No spaces`<br>Output contains `'Level'` | PASS |

Run all automated tests from the repository root with `python run_tests.py`.
