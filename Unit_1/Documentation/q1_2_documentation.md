# Q1.2 - Text Forensics & Password Policy Auditor

**Name:** Your Name | **Roll No:** Your RollNo | **Unit:** 1 (Python Fundamentals, Strings & Tuples)

**Topic:** Strings, Slicing, Methods & Conditional Logic

## 1. Aim
Analyse a paragraph (counts, character breakdown, palindromes, reversed words, masking) and score a password against 5 security rules.

## 2. Concepts Used
- String slicing (`[::-1]`)
- Built-in string methods (`isupper`, `isdigit`, `lower`, `count`)
- Regular expressions for words and masking
- Conditional logic and dictionaries
- f-string formatting

## 3. Algorithm / Flow
1. Start
2. Input paragraph and password
3. Extract words and sentences
4. Count upper / lower / digits / special / spaces
5. Find palindromes and reverse words (slicing)
6. Mask emails and phone numbers
7. Check 5 password rules
8. Strength score = rules passed
9. Print report and strength
10. End

![Flowchart](../Diagrams/q1_2_flowchart.png)

## 4. Files
- Source: `q1_2_text_forensics.py`

## 5. How to Run
```bash
cd Unit_1
python q1_2_text_forensics.py
```

## 6. Sample Output
![Output](../Screenshots/q1_2_output.png)

```text
Enter a multi-word paragraph: Madam saw a racecar at noon. Mail me at rahul.k@gmail.com or call 9876543210.
Enter a candidate password: My@Pass#2026

==================================================
 TEXT FORENSICS REPORT
==================================================
Words            : 16
Sentences        : 4
Uppercase        : 2
Lowercase        : 48
Digits           : 10
Special symbols  : 5
Spaces           : 12
Palindrome words : ['Madam', 'noon', 'racecar']
Reversed words   : madaM was a racecar ta noon liaM em ta luhar k liamg moc ro llac 0123456789
Masked preview   : Madam saw a racecar at noon. Mail me at r******@gmail.com or call ******3210.

==================================================
 PASSWORD AUDIT
==================================================
[PASS] Length >= 10
[PASS] Mixed case
[PASS] Contains digit
[PASS] Contains symbol
[PASS] No spaces
Strength score: 5/5 (Very Strong)
```

## 7. Test Cases
See [`../Test_Cases/q1_2_test_cases.md`](../Test_Cases/q1_2_test_cases.md).

## 8. Viva Questions
- **What does `s[::-1]` do?**  
  It slices the string with step -1, which returns the reversed string.
- **How is a palindrome word detected?**  
  Lower-case the word and compare it with its reverse.
- **Why use `re.sub` with a function for masking?**  
  The function receives each match and returns its masked replacement.

## 9. Conclusion
The program for Q1.2 runs correctly and demonstrates: Strings, Slicing, Methods & Conditional Logic.
