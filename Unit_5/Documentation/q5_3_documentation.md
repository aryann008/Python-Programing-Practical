# Q5.3 - Executive Business Analytics Dashboard

**Name:** Your Name | **Roll No:** Your RollNo | **Unit:** 5 (Pandas & Matplotlib)

**Topic:** Figure/Axes, Styling, Legends, Subplots & Saving Plots

## 1. Aim
A single 2x2 Matplotlib figure with line, scatter, bar and histogram plots saved as `dashboard.png`.

## 2. Concepts Used
- Object-oriented API `fig, axes = plt.subplots(2, 2)`
- Line, scatter (with trend line), bar, histogram
- `suptitle`, legends, axis formatters
- `tight_layout`
- NumPy random data and `np.polyfit`

## 3. Algorithm / Flow
1. Start
2. Create 12-month DataFrame and category data
3. Create 2x2 figure and axes
4. Line plot: revenue vs expenses
5. Scatter plot: ad spend vs profit + trend
6. Bar chart: category sales
7. Histogram: order values
8. suptitle, tight_layout, save dashboard.png
9. End

![Flowchart](../Diagrams/q5_3_flowchart.png)

## 4. Files
- Source: `q5_3_dashboard.py`
- Generated: `dashboard.png`

## 5. How to Run
```bash
cd Unit_5
python q5_3_dashboard.py
```

## 6. Sample Output
![Output](../Screenshots/q5_3_output.png)

```text
   Month  Revenue  Expenses  Profit  AdSpend
0    Jan    205.0     148.0    70.5       27
1    Feb    212.4     156.1    74.8       37
2    Mar    239.7     182.2    74.5       34
3    Apr    246.1     166.3    93.3       27
4    May    258.5     173.4    91.6       13
5    Jun    273.8     192.5    89.4       16
6    Jul    311.2     190.5   147.1       53
7    Aug    301.5     208.6    97.9       10
8    Sep    328.9     212.7   128.7       25
9    Oct    351.3     237.8   134.5       42
10   Nov    371.6     232.9   155.2       33
11   Dec    392.0     255.0   155.5       37
Saved dashboard.png
```

## 7. Test Cases
See [`../Test_Cases/q5_3_test_cases.md`](../Test_Cases/q5_3_test_cases.md).

## 8. Viva Questions
- **Why use `fig, axes = plt.subplots()`?**  
  It gives explicit Figure and Axes objects (object-oriented API) for precise control.
- **What does `tight_layout` do?**  
  Adjusts spacing so titles and labels do not overlap.
- **What does `np.polyfit(x, y, 1)` return?**  
  Slope and intercept of the best-fit line.

## 9. Conclusion
The program for Q5.3 runs correctly and demonstrates: Figure/Axes, Styling, Legends, Subplots & Saving Plots.
