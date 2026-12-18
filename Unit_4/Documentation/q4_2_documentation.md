# Q4.2 - Structured Data ETL Pipeline (CSV to JSON, XML & HTML)

**Name:** Your Name | **Roll No:** Your RollNo | **Unit:** 4 (File Handling & NumPy)

**Topic:** CSV, JSON, XML & HTML File Handling

## 1. Aim
Create a CSV, compute statistics, filter by threshold and export to JSON, XML and a styled HTML table.

## 2. Concepts Used
- `csv.writer` / `csv.DictReader`
- `json.dump` with indent
- `xml.etree.ElementTree`
- Generating styled HTML
- Group statistics with `defaultdict`

## 3. Algorithm / Flow
1. Start
2. Write 12 records to students.csv
3. Read CSV with DictReader
4. Mean, min, max and group counts
5. Score >= threshold ?
6. Export filtered data to JSON
7. Export filtered data to XML
8. Export filtered data to HTML
9. Print summary
10. End

![Flowchart](../Diagrams/q4_2_flowchart.png)

## 4. Files
- Source: `q4_2_csv_etl.py`
- Generated: `students.csv`
- Generated: `output.json`
- Generated: `output.xml`
- Generated: `report.html`

## 5. How to Run
```bash
cd Unit_4
python q4_2_csv_etl.py
```

## 6. Sample Output
![Output](../Screenshots/q4_2_output.png)

```text
Records: 12 | Mean: 67.33 | Min: 35.0 | Max: 94.0
  CSE    count=4 mean=61.0
  ECE    count=3 mean=76.67
  ME     count=3 mean=65.33
  CIVIL  count=2 mean=69.0
Records with Score >= 60: 8
Created: students.csv, output.json, output.xml, report.html
```

## 7. Test Cases
See [`../Test_Cases/q4_2_test_cases.md`](../Test_Cases/q4_2_test_cases.md).

## 8. Viva Questions
- **Why `newline=''` when writing CSV?**  
  It prevents blank lines between rows on Windows.
- **How is XML built?**  
  With `ET.Element` / `ET.SubElement`, then written by `ElementTree.write`.
- **What does `json.dump(..., indent=4)` do?**  
  Writes human-readable, indented JSON.

## 9. Conclusion
The program for Q4.2 runs correctly and demonstrates: CSV, JSON, XML & HTML File Handling.
