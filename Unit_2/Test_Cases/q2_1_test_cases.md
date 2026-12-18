# Test Cases - Q2.1: Modular Retail Inventory & Billing System

**Program:** `q2_1_retail_billing.py`  |  **Unit:** 2

| ID | Test Description | Input (one value per line) | Expected Result | Status |
|----|------------------|----------------------------|-----------------|--------|
| T1 | Large order gets 15% discount | P101<br>1<br>P103<br>10<br>BAD<br>P104<br>2<br>done | Output contains `Discount (15%)`<br>Output contains `GRAND TOTAL (rounded up)`<br>Output contains `Invalid code.`<br>Output contains `Promo not yet tried     : {'Grocery'}` | PASS |
| T2 | Subtotal 1000 gets 5% discount | P102<br>2<br>done | Output contains `Discount (5%)`<br>Output contains `Subtotal` | PASS |
| T3 | Quantity above stock is rejected | P101<br>10<br>done | Output contains `Invalid quantity / insufficient stock.`<br>Output contains `Cart empty.` | PASS |

Run all automated tests from the repository root with `python run_tests.py`.
