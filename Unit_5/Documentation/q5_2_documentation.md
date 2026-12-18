# Q5.2 - Multi-Chart Student Performance Report

**Name:** Your Name | **Roll No:** Your RollNo | **Unit:** 5 (Pandas & Matplotlib)

**Topic:** Pandas + Matplotlib: Bar, Pie & Histogram Charts

## 1. Aim
Build a 25-student DataFrame, compute averages, totals and grades, and save bar, pie and histogram charts at 300 DPI.

## 2. Concepts Used
- Pandas DataFrame, `pd.cut` for grading
- `value_counts`, `mean`, column arithmetic
- Matplotlib `plt.subplots` bar, pie (explode) and hist
- Legends, grids, titles, value labels
- `savefig(dpi=300)`

## 3. Algorithm / Flow
1. Start
2. Create DataFrame (25 students x 5 subjects)
3. Compute Total and Percentage
4. Assign grade with pd.cut
5. Bar chart of subject averages
6. Pie chart of grade share (explode top)
7. Histogram of percentages
8. Save PNGs at 300 DPI
9. End

![Flowchart](../Diagrams/q5_2_flowchart.png)

## 4. Files
- Source: `q5_2_student_charts.py`
- Generated: `bar_chart.png`
- Generated: `pie_chart.png`
- Generated: `histogram.png`
- Generated: `students_data.csv`

## 5. How to Run
```bash
cd Unit_5
python q5_2_student_charts.py
```

## 6. Sample Output
![Output](../Screenshots/q5_2_output.png)

```text
  Student  Maths  Physics  Chemistry  ...  Computer  Total  Percentage  Grade
0     S01     81       44         90  ...        53    318        63.6      C
1     S02     32       51         82  ...        59    255        51.0      D
2     S03     67       31         93  ...        50    330        66.0      C
3     S04     62       87         51  ...        88    366        73.2      C
4     S05     71       89         44  ...        91    386        77.2      B

[5 rows x 9 columns] 

Maths        59.76
Physics      57.68
Chemistry    72.36
English      63.72
Computer     60.20
dtype: float64 

Grade
C    13
D    10
B     2
F     0
A     0
Name: count, dtype: int64

Saved bar_chart.png, pie_chart.png, histogram.png
```

## 7. Test Cases
See [`../Test_Cases/q5_2_test_cases.md`](../Test_Cases/q5_2_test_cases.md).

## 8. Viva Questions
- **What does `pd.cut` do?**  
  Bins numeric values into labelled ranges (grade bands).
- **How is a pie slice exploded?**  
  Pass an `explode` list to `ax.pie`.
- **Why `matplotlib.use('Agg')`?**  
  Renders to files without opening a window.

## 9. Conclusion
The program for Q5.2 runs correctly and demonstrates: Pandas + Matplotlib: Bar, Pie & Histogram Charts.
