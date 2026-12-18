# Q2.3 - Fault-Tolerant Scientific Calculator & Logger

**Name:** Your Name | **Roll No:** Your RollNo | **Unit:** 2 (Collections, Modules & Functions)

**Topic:** Functions, Standard Library & Exception Handling

## 1. Aim
Scientific calculator using `math` with try-except-else-finally, a custom exception and an in-memory calculation history.

## 2. Concepts Used
- `math` module (pow, sqrt, log, sin, cos, tan)
- `try / except / else / finally`
- Custom exception `NegativeSqrtError`
- Handling `ValueError`, `ZeroDivisionError`, `OverflowError`
- List of dicts as history

## 3. Algorithm / Flow
1. Start
2. Read operation (quit to exit)
3. Operation valid ?
4. Read operand(s)
5. calculate() using math module
6. Exception raised ?
7. else: print result and log to history
8. finally: print audit count
9. On quit print history
10. End

![Flowchart](../Diagrams/q2_3_flowchart.png)

## 4. Files
- Source: `q2_3_scientific_calculator.py`

## 5. How to Run
```bash
cd Unit_2
python q2_3_scientific_calculator.py
```

## 6. Sample Output
![Output](../Screenshots/q2_3_output.png)

```text
Operations: add sub mul div pow sqrt log sin cos tan | 'quit' to exit
(trig functions take degrees; log is natural, optional 2nd arg = base)

Operation: add
First number: 5
Second number: 3
Result = 8.0
[audit] operations logged so far: 1

Operation: quit

--- HISTORY ---
1. add(5.0, 3.0) = 8.0
```

## 7. Test Cases
See [`../Test_Cases/q2_3_test_cases.md`](../Test_Cases/q2_3_test_cases.md).

## 8. Viva Questions
- **When does the `else` block run?**  
  Only when the `try` block raised no exception.
- **When does `finally` run?**  
  Always, whether or not an exception occurred.
- **Why define a custom exception?**  
  To signal a domain-specific error clearly (negative square root).

## 9. Conclusion
The program for Q2.3 runs correctly and demonstrates: Functions, Standard Library & Exception Handling.
