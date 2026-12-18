# Q4.1 - Multi-File Log Analyzer & Report Generator

**Name:** Your Name | **Roll No:** Your RollNo | **Unit:** 4 (File Handling & NumPy)

**Topic:** Text File Modes (r/w/a), File Objects & Context Managers

## 1. Aim
Generate `server.log`, analyse it, write `report.txt` and append an execution record to `audit.txt`.

## 2. Concepts Used
- File modes `w`, `r`, `a`
- `with` context manager
- `collections.Counter`
- Regular expressions for word extraction
- `datetime` timestamps

## 3. Algorithm / Flow
1. Start
2. Write 25 log lines to server.log (mode w)
3. Read file line by line (mode r)
4. Count lines, words, characters
5. Count INFO / WARNING / ERROR
6. Find top 5 frequent words
7. Write report.txt (mode w)
8. Append timestamp to audit.txt (mode a)
9. Print report
10. End

![Flowchart](../Diagrams/q4_1_flowchart.png)

## 4. Files
- Source: `q4_1_log_analyzer.py`
- Generated: `server.log`
- Generated: `report.txt`
- Generated: `audit.txt`

## 5. How to Run
```bash
cd Unit_4
python q4_1_log_analyzer.py
```

## 6. Sample Output
![Output](../Screenshots/q4_1_output.png)

```text
SERVER LOG REPORT
==============================
Total lines      : 25
Total words      : 145
Total characters : 1202

Severity counts:
  INFO    : 15
  WARNING : 1
  ERROR   : 9

Top 5 frequent words:
  user        : 7
  cache       : 4
  cleared     : 4
  successfully: 4
  logout      : 4

Files written: server.log, report.txt, audit.txt
```

## 7. Test Cases
See [`../Test_Cases/q4_1_test_cases.md`](../Test_Cases/q4_1_test_cases.md).

## 8. Viva Questions
- **Why use `with open()`?**  
  It closes the file automatically, even if an error occurs.
- **Difference between modes `w` and `a`?**  
  `w` overwrites the file; `a` appends to the end.
- **How is the top-5 computed?**  
  `Counter.most_common(5)` on the word frequencies.

## 9. Conclusion
The program for Q4.1 runs correctly and demonstrates: Text File Modes (r/w/a), File Objects & Context Managers.
