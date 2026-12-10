# Day 4 – Loops and Number Programs

**Username:** Mouleshwar

Slab billing, tables, factorial, reverse, palindrome and number patterns.

**Code files:** [`day4_1st_.py`](day4_1st_.py)

Each program below has a question, a sample input, the expected sample output, the code exactly as written in the file, and the output from running that code with the sample input. In the **Output** blocks, the text you type is shown right after each prompt.

## Programs

| No. | Program | File | Lines |
| --- | --- | --- | --- |
| 1 | [Electricity Bill with Four Slabs](#1-electricity-bill-with-four-slabs) | `day4_1st_.py` | 2–6 |
| 2 | [Multiplication Table](#2-multiplication-table) | `day4_1st_.py` | 11–13 |
| 3 | [Factors of a Number (incomplete)](#3-factors-of-a-number-incomplete) | `day4_1st_.py` | 16–19 |
| 4 | [Factorial of a Number](#4-factorial-of-a-number) | `day4_1st_.py` | 23–28 |
| 5 | [Reverse a Number](#5-reverse-a-number) | `day4_1st_.py` | 31–39 |
| 6 | [Count the Digits of a Number](#6-count-the-digits-of-a-number) | `day4_1st_.py` | 42–48 |
| 7 | [Palindrome Number](#7-palindrome-number) | `day4_1st_.py` | 51–59 |
| 8 | [Number Triangle (Right Angle)](#8-number-triangle-right-angle) | `day4_1st_.py` | 63–68 |
| 9 | [Inverted Number Triangle](#9-inverted-number-triangle) | `day4_1st_.py` | 73–79 |
| 10 | [Second Largest Element](#10-second-largest-element) | `day4_1st_.py` | 82–95 |

---

## 1. Electricity Bill with Four Slabs

**File:** [`day4_1st_.py`](day4_1st_.py) (lines 2–6)

### Question

Read the units used. Charge 2 per unit (first 100), 3 (next 100), 5 (next 100) and 7 per unit above 300.

### Sample Input

```text
350
```

### Sample Output

```text
FINAL BILL AMOUNT: 1350
```

### Code

```python
#electricity bill

unit=int(input("Enter the bill amount:"))
final=min(unit,100)*2+min(max(unit-100,0),100)*3+min(max(unit-200,0),100)*5+max(unit-300,0)*7
print("FINAL BILL AMOUNT:",final)       
```

### Output

```text
Enter the bill amount:350
FINAL BILL AMOUNT: 1350
```

---

## 2. Multiplication Table

**File:** [`day4_1st_.py`](day4_1st_.py) (lines 11–13)

### Question

Read a number and print its multiplication table.

### Sample Input

```text
5
```

### Sample Output

```text
5 X 1 = 5
5 X 2 = 10
5 X 3 = 15
5 X 4 = 20
5 X 5 = 25
5 X 6 = 30
5 X 7 = 35
5 X 8 = 40
5 X 9 = 45
```

### Code

```python
num=int(input("Enter the number :"))
for i in range(1,10):
    print(num,"X",i,"=",(num*i))
```

### Output

```text
Enter the number :5
5 X 1 = 5
5 X 2 = 10
5 X 3 = 15
5 X 4 = 20
5 X 5 = 25
5 X 6 = 30
5 X 7 = 35
5 X 8 = 40
5 X 9 = 45
```

> **Note:** `range(1,10)` stops at 9, so the table ends at 5 X 9. Use `range(1,11)` to include 10.

---

## 3. Factors of a Number (incomplete)

**File:** [`day4_1st_.py`](day4_1st_.py) (lines 16–19)

### Question

Read a number and print all its factors.

### Sample Input

```text
12
```

### Sample Output

```text
1
2
3
4
6
12
```

### Code

```python
#factor identification
num=int(input("Enter the number:"))
for i in range(1,num+1):
   print((num%i==0)*i c)
```

### Output

```text
  File "day4_1st_.py", line 19
    print((num%i==0)*i c)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
```

> **Note:** `print((num%i==0)*i c)` has a stray `c`, so Python reports a SyntaxError. Without it, the line would print each factor (and 0 for non-factors).

---

## 4. Factorial of a Number

**File:** [`day4_1st_.py`](day4_1st_.py) (lines 23–28)

### Question

Read a number and print its factorial.

### Sample Input

```text
5
```

### Sample Output

```text
Factorial value of 5 is: 120
```

### Code

```python
#factorial
a=int(input("Enter the value :"))
fact=1
for i in range(2,a):
    fact*=i
print("Factorial value of",a,"is:",fact)
```

### Output

```text
Enter the value :5
Factorial value of 5 is: 24
```

> **Note:** `range(2,a)` stops before `a`, so 5 gives 2 × 3 × 4 = 24. Use `range(2, a+1)` to include `a`.

---

## 5. Reverse a Number

**File:** [`day4_1st_.py`](day4_1st_.py) (lines 31–39)

### Question

Read a number and print its digits in reverse order.

### Sample Input

```text
1234
```

### Sample Output

```text
4321
```

### Code

```python
#reverse a number
num=int(input("Enter the number:"))
rev=0
numm=str(num)
for i in range(1,len(numm)+1):
    digit=num%10
    rev=rev*10+digit
    num//=10
print(rev)
```

### Output

```text
Enter the number:1234
4321
```

---

## 6. Count the Digits of a Number

**File:** [`day4_1st_.py`](day4_1st_.py) (lines 42–48)

### Question

Read a number and count how many digits it has.

### Sample Input

```text
12345
```

### Sample Output

```text
5
```

### Code

```python
#counting digit ofnumber
num=int(input("Enter the number:"))
count=0
for i in range(0,len(str(num))):
    count+=1
    num//=10
print(count)
```

### Output

```text
Enter the number:12345
5
```

---

## 7. Palindrome Number

**File:** [`day4_1st_.py`](day4_1st_.py) (lines 51–59)

### Question

Read a number and check whether it is a palindrome.

### Sample Input

```text
121
```

### Sample Output

```text
Palindrome
```

### Code

```python
#palindrome
num=int(input("Enter the number:"))
z=num
rev=0
for i in range(0,len(str(num))):
    digit=num%10
    rev=rev*10+digit
    num//=10
print(["Not a Palindrome","Palindrome"][z==rev])
```

### Output

```text
Enter the number:121
Palindrome
```

---

## 8. Number Triangle (Right Angle)

**File:** [`day4_1st_.py`](day4_1st_.py) (lines 63–68)

### Question

Read n and print a right-angled triangle where row i shows the numbers 1 to i.

### Sample Input

```text
5
```

### Sample Output

```text
1
12
123
1234
12345
```

### Code

```python
#star patern printing(right angle triangle)
a=int(input("Enter the number :"))
for i in range(1,a+1):
    for j in range(1,i+1):
        print(j,end="")
    print()
```

### Output

```text
Enter the number :5
1
12
123
1234
12345
```

---

## 9. Inverted Number Triangle

**File:** [`day4_1st_.py`](day4_1st_.py) (lines 73–79)

### Question

Read n and print an inverted triangle where each row counts from 0 and has one number fewer than the row above.

### Sample Input

```text
5
```

### Sample Output

```text
01234
0123
012
01
0
```

### Code

```python
#star patern printing(right angle triangle)
    
a=int(input("Enter the number :"))
for i in range(a,0,-1):
    for j in range(i):
        print(j,end="")
    print()
```

### Output

```text
Enter the number :5
01234
0123
012
01
0
```

---

## 10. Second Largest Element

**File:** [`day4_1st_.py`](day4_1st_.py) (lines 82–95)

### Question

Read the size of an array and its values one by one. Print the second largest value.

### Sample Input

```text
4
10
40
30
20
```

### Sample Output

```text
30
```

### Code

```python
large=0
second=0
b=int(input("Enter the size of array :"))
for i in range(b):
    
    a=int(input("Enter the value :"))
   
    if a>large:
       
       second=large
       large=a
    elif a>second:
        second
print(second)
```

### Output

```text
Enter the size of array :4
Enter the value :10
Enter the value :40
Enter the value :30
Enter the value :20
10
```

> **Note:** In the `elif` branch, the line `second` is missing `=a`, so a value between the largest and the second largest is never stored. With 10, 40, 30, 20 it prints 10 instead of 30.

---

[⬅ Back to all days](../README.md)
