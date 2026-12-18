# Test Cases - Q4.2: Structured Data ETL Pipeline (CSV to JSON, XML & HTML)

**Program:** `q4_2_csv_etl.py`  |  **Unit:** 4

| ID | Test Description | Input (one value per line) | Expected Result | Status |
|----|------------------|----------------------------|-----------------|--------|
| T1 | Statistics | *(no input needed)* | Output contains `Records: 12`<br>Output contains `Mean: 67.33`<br>Output contains `Min: 35.0`<br>Output contains `Max: 94.0`<br>File `students.csv` is created | PASS |
| T2 | Filtering | *(no input needed)* | Output contains `Records with Score >= 60: 8` | PASS |
| T3 | All three exports exist | *(no input needed)* | Output contains `Created: students.csv, output.json, output.xml, report.html`<br>File `output.json` is created<br>File `output.xml` is created<br>File `report.html` is created | PASS |

Run all automated tests from the repository root with `python run_tests.py`.
