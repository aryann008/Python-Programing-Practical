# Q1.3 - Immutable Student Gradebook Analytics

**Name:** Your Name | **Roll No:** Your RollNo | **Unit:** 1 (Python Fundamentals, Strings & Tuples)

**Topic:** Tuples, Packing/Unpacking, Nested Loops & Formatting

## 1. Aim
Store N students as a nested tuple and compute totals, percentages, grades, topper, lowest scorer, subject averages and ranking.

## 2. Concepts Used
- Nested tuples `(roll, name, (m1..m4))`
- Tuple packing and unpacking
- Immutability (tuples rebuilt with `+=`)
- `max` / `min` / `sorted` with `key=lambda`
- Formatted tabular output

## 3. Algorithm / Flow
1. Start
2. Input N students (roll, name, 4 marks)
3. Pack each record into a nested tuple
4. Unpack: total, percentage, grade
5. All subjects >= 40 ?
6. Find topper and lowest scorer
7. Compute subject-wise averages
8. Rank names by percentage (tuple)
9. Print formatted table and summary
10. End

![Flowchart](../Diagrams/q1_3_flowchart.png)

## 4. Files
- Source: `q1_3_gradebook.py`

## 5. How to Run
```bash
cd Unit_1
python q1_3_gradebook.py
```

## 6. Sample Output
![Output](../Screenshots/q1_3_output.png)

```text
Number of students: 3

Student 1 roll no: 1
Name: Asha
  Marks in subject 1 (out of 100): 90
  Marks in subject 2 (out of 100): 85
  Marks in subject 3 (out of 100): 95
  Marks in subject 4 (out of 100): 88

Student 2 roll no: 2
Name: Ben
  Marks in subject 1 (out of 100): 60
  Marks in subject 2 (out of 100): 55
  Marks in subject 3 (out of 100): 70
  Marks in subject 4 (out of 100): 45

Student 3 roll no: 3
Name: Cara
  Marks in subject 1 (out of 100): 35
  Marks in subject 2 (out of 100): 80
  Marks in subject 3 (out of 100): 75
  Marks in subject 4 (out of 100): 66

--------------------------------------------------------------
Roll  Name              Total   Percent  Grade  AllPass
--------------------------------------------------------------
1     Asha              358.0    89.50%      B      Yes
2     Ben               230.0    57.50%      D      Yes
3     Cara              256.0    64.00%      C       No

Class topper    : Asha (89.50%)
Lowest scorer   : Ben (57.50%)
Subject 1 average: 61.67
Subject 2 average: 73.33
Subject 3 average: 80.00
Subject 4 average: 66.33
Passed all subjects: 2 of 3
Ranked names    : ('Asha', 'Cara', 'Ben')
```

## 7. Test Cases
See [`../Test_Cases/q1_3_test_cases.md`](../Test_Cases/q1_3_test_cases.md).

## 8. Viva Questions
- **Why are tuples called immutable?**  
  Their elements cannot be changed after creation; to 'add' a student we build a new tuple.
- **What is tuple unpacking?**  
  Assigning tuple items to several variables at once, e.g. `roll, name, (m1, m2, m3, m4) = record`.
- **What does `key=lambda r: r[3]` do?**  
  It tells `max`/`sorted` to compare records by the percentage field.

## 9. Conclusion
The program for Q1.3 runs correctly and demonstrates: Tuples, Packing/Unpacking, Nested Loops & Formatting.
