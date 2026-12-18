# Q2.1 - Modular Retail Inventory & Billing System

**Name:** Your Name | **Roll No:** Your RollNo | **Unit:** 2 (Collections, Modules & Functions)

**Topic:** Lists, Sets, Dictionaries & Custom Modules

## 1. Aim
Billing system split into a helper module and a driver: nested-dict inventory, list cart, set operations on categories, tiered discount, GST and a timestamped invoice.

## 2. Concepts Used
- Custom module `billing_utils.py` imported with `import ... as`
- Standard libraries `math`, `datetime`
- Nested dictionaries for inventory
- List of dicts for the cart
- Set intersection / difference for promo categories

## 3. Algorithm / Flow
1. Start
2. Load inventory (nested dict)
3. Read product code and quantity
4. Valid code and enough stock ?
5. Add to cart list, add category to set
6. Subtotal, tiered discount (billing_utils)
7. GST 18% and round up total
8. Set ops: promo bought / not tried
9. Print timestamped invoice
10. End

![Flowchart](../Diagrams/q2_1_flowchart.png)

## 4. Files
- Source: `q2_1_retail_billing.py`  (+ helper `billing_utils.py`)

## 5. How to Run
```bash
cd Unit_2
python q2_1_retail_billing.py
```

## 6. Sample Output
![Output](../Screenshots/q2_1_output.png)

```text
--- INVENTORY ---
P101: Laptop     Rs. 45000.00  stock=5
P102: Mouse      Rs.   500.00  stock=50
P103: Notebook   Rs.    60.00  stock=200
P104: Pen Pack   Rs.   120.00  stock=100
P105: Rice 5kg   Rs.   350.00  stock=40

Enter product code and quantity (type 'done' to finish)
Product code: P101
Quantity: 1
Product code: P103
Quantity: 10
Product code: BAD
Invalid code.
Product code: P104
Quantity: 2
Product code: done

=================================================
INVOICE   18-12-2026 12:42:05
=================================================
Item                  Qty     Price       Total
Laptop                  1  45000.00    45000.00
Notebook               10     60.00      600.00
Pen Pack                2    120.00      240.00
-------------------------------------------------
Subtotal                               45840.00
Discount (15%)                         -6876.00
GST (18%)                               7013.52
GRAND TOTAL (rounded up)               45978.00
=================================================
Categories purchased    : {'Electronics', 'Stationery'}
Promo categories bought : {'Stationery'}
Promo not yet tried     : {'Grocery'}
```

## 7. Test Cases
See [`../Test_Cases/q2_1_test_cases.md`](../Test_Cases/q2_1_test_cases.md).

## 8. Viva Questions
- **Why split code into a module?**  
  Reusability and cleaner structure: helpers live in `billing_utils.py` and the driver imports them.
- **Which set operations were used?**  
  Intersection (`&`) for promo categories bought and difference (`-`) for promos not yet tried.
- **Why `math.ceil` on the grand total?**  
  Bills are rounded up to the next whole rupee.

## 9. Conclusion
The program for Q2.1 runs correctly and demonstrates: Lists, Sets, Dictionaries & Custom Modules.
