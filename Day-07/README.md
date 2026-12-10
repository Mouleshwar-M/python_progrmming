# Day 7 – Lists, Tuples and Matrices

**Username:** Mouleshwar

Duplicates, largest elements, rotation, frequency, leaders and matrix programs.

**Code files:** [`day_un2.py`](day_un2.py), [`day_un2_2nd_.py`](day_un2_2nd_.py)

Each program below has a question, a sample input, the expected sample output, the code exactly as written in the file, and the output from running that code with the sample input. In the **Output** blocks, the text you type is shown right after each prompt.

## Programs

| No. | Program | File | Lines |
| --- | --- | --- | --- |
| 1 | [Column-wise Sum of a Matrix](#1-column-wise-sum-of-a-matrix) | `day_un2.py` | 2–10 |
| 2 | [First, Second and Third Largest Elements](#2-first-second-and-third-largest-elements) | `day_un2.py` | 15–32 |
| 3 | [Remove Duplicates from a List](#3-remove-duplicates-from-a-list) | `day_un2.py` | 34–51 |
| 4 | [Remove Duplicates (Keep Order)](#4-remove-duplicates-keep-order) | `day_un2_2nd_.py` | 1–6 |
| 5 | [First and Second Largest](#5-first-and-second-largest) | `day_un2_2nd_.py` | 9–20 |
| 6 | [Separate Positive, Negative and Zero Values](#6-separate-positive-negative-and-zero-values) | `day_un2_2nd_.py` | 23–36 |
| 7 | [Rotate a List Right by Two Positions](#7-rotate-a-list-right-by-two-positions) | `day_un2_2nd_.py` | 40–46 |
| 8 | [Common Elements of Two Lists](#8-common-elements-of-two-lists) | `day_un2_2nd_.py` | 49–53 |
| 9 | [Count Even and Odd Numbers](#9-count-even-and-odd-numbers) | `day_un2_2nd_.py` | 56–65 |
| 10 | [Salary Hike with a Tuple](#10-salary-hike-with-a-tuple) | `day_un2_2nd_.py` | 68–73 |
| 11 | [Merge Two Lists Alternately](#11-merge-two-lists-alternately) | `day_un2_2nd_.py` | 76–82 |
| 12 | [Row with the Highest Total](#12-row-with-the-highest-total) | `day_un2_2nd_.py` | 85–101 |
| 13 | [Remove All Occurrences of a Value](#13-remove-all-occurrences-of-a-value) | `day_un2_2nd_.py` | 104–110 |
| 14 | [Frequency of Each Element](#14-frequency-of-each-element) | `day_un2_2nd_.py` | 114–123 |
| 15 | [Find Missing Numbers from 1 to 10](#15-find-missing-numbers-from-1-to-10) | `day_un2_2nd_.py` | 128–133 |
| 16 | [Leaders in a List](#16-leaders-in-a-list) | `day_un2_2nd_.py` | 137–147 |
| 17 | [Move Zeros to the End](#17-move-zeros-to-the-end) | `day_un2_2nd_.py` | 151–159 |
| 18 | [Longest Increasing Run](#18-longest-increasing-run) | `day_un2_2nd_.py` | 163–177 |
| 19 | [Pairs with a Given Sum](#19-pairs-with-a-given-sum) | `day_un2_2nd_.py` | 181–187 |
| 20 | [Rotate a Matrix 90 Degrees Clockwise](#20-rotate-a-matrix-90-degrees-clockwise) | `day_un2_2nd_.py` | 192–205 |
| 21 | [Diagonal Difference of a Matrix](#21-diagonal-difference-of-a-matrix) | `day_un2_2nd_.py` | 210–225 |
| 22 | [Transpose of a Matrix](#22-transpose-of-a-matrix) | `day_un2_2nd_.py` | 227–239 |

---

## 1. Column-wise Sum of a Matrix

**File:** [`day_un2.py`](day_un2.py) (lines 2–10)

### Question

Find the sum of each column of a 3 × 3 matrix (swap the indexes to get row-wise sums).

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[40, 90, 180]
```

### Code

```python
#row wise and column wise addition
a=[[10,20,30],[10,30,60],[20,40,90]]
total=[]
for i in range(len(a[0])):
    s=0
    for j in range(len(a)):
        s+=a[j][i]   #change i with j for row wise addition
    total.append(s)
print(total)
```

### Output

```text
[40, 90, 180]
```

---

## 2. First, Second and Third Largest Elements

**File:** [`day_un2.py`](day_un2.py) (lines 15–32)

### Question

Find the three largest values in a list in a single pass.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
First largest number: 8
Second largest number 7
Third largest number: 6
```

### Code

```python
#first and second and third largest element
a=[1,3,5,6,7,8]
large=0
second=0
third=0
for i in a:
    if i>large:
        third=second
        second=large
        large=i
    elif i>second :
        third=second
        second=i
    elif i>thirid:
        third=i
print("First largest number:",large)
print("Second largest number",second)
print("Third largest number:",third)
```

### Output

```text
First largest number: 8
Second largest number 7
Third largest number: 6
```

> **Note:** The last `elif` uses the misspelt name `thirid`. It is never reached for this sorted list, but other lists would stop with a NameError.

---

## 3. Remove Duplicates from a List

**File:** [`day_un2.py`](day_un2.py) (lines 34–51)

### Question

Remove repeated values from a list, keeping the first occurrence of each. (A commented-out version that also counts repeats is kept in the file.)

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[12, 23, 14, 56]
```

### Code

```python
#remove duplication
a=[12,23,23,14,14,56]
rev=[]
'''
for i in a:
    if i not in rev:
        count=0
        for j in a:
            if i==j:
                count+=1
        if count>1:
            print(i,"repeats",count,"Times")
        rev.append(i)'''
for i in a:
    if i not in rev:
        rev.append(i)

print(rev)
```

### Output

```text
[12, 23, 14, 56]
```

---

## 4. Remove Duplicates (Keep Order)

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 1–6)

### Question

Create a new list that keeps the first occurrence of each value.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[10, 20, 30, 40, 50]
```

### Code

```python
a = [10, 20, 10, 30, 20, 40, 50, 30]
result=[]
for i in a:
    if i not in result:
        result.append(i)
print(result)
```

### Output

```text
[10, 20, 30, 40, 50]
```

---

## 5. First and Second Largest

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 9–20)

### Question

Find the largest and second largest distinct values in a list.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
First largest: 90
Second largest: 78
```

### Code

```python
a = [45, 90, 67, 90, 34, 78, 67]
first=0
second=0
for i in a:
    if i>first:
        second=first
        first=i
    elif i>second and i!=first:
        second=i
        
print("First largest:",first)
print("Second largest:",second)
```

### Output

```text
First largest: 90
Second largest: 78
```

---

## 6. Separate Positive, Negative and Zero Values

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 23–36)

### Question

Split a list into positive numbers, negative numbers and zeros.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
Positive list: [20, 30, 8]
Negative list: [-10, -5, -15]
Zeros : [0, 0]
```

### Code

```python
a = [-10, 20, 0, -5, 30, -15, 0, 8]
positive=[]
negative=[]
zero=[]
for i in a:
    if i>0:
        positive.append(i)
    elif i<0:
        negative.append(i)
    elif i==0:
        zero.append(i) 
print("Positive list:",positive)
print("Negative list:",negative)
print("Zeros :",zero)
```

### Output

```text
Positive list: [20, 30, 8]
Negative list: [-10, -5, -15]
Zeros : [0, 0]
```

---

## 7. Rotate a List Right by Two Positions

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 40–46)

### Question

Move the last two elements of a list to the front.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[50, 60, 10, 20, 30, 40]
```

### Code

```python
a = [10, 20, 30, 40, 50, 60]
#result=a[-2:]+a[:-2]
for i in range(2):
    x=a.pop()
    a.insert(0,x)
print(a)
#print(result)
```

### Output

```text
[50, 60, 10, 20, 30, 40]
```

---

## 8. Common Elements of Two Lists

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 49–53)

### Question

Print the elements of the first list that also appear in the second list.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
30
40
```

### Code

```python
a = [10, 20, 30, 40, 20]
b = [30, 40, 50, 60, 30]
for i in a:
    if i in b:
        print(i)
```

### Output

```text
30
40
```

---

## 9. Count Even and Odd Numbers

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 56–65)

### Question

Count how many numbers in a list are even and how many are odd.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
EVEN Count: 4
ODD Count: 4
```

### Code

```python
a = [12, 15, 18, 21, 24, 27, 30, 33]
e_c=0
o_c=0
for i in a:
    if i%2==0:
        e_c+=1
    else:
        o_c+=1
print("EVEN Count:",e_c)
print("ODD Count:",o_c)
```

### Output

```text
EVEN Count: 4
ODD Count: 4
```

---

## 10. Salary Hike with a Tuple

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 68–73)

### Question

Unpack an employee tuple (name, roll, salary), add a 10% hike and build a new tuple.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
('Arun', 101, 33000.0)
```

### Code

```python
employee = ("Arun", 101, 30000)
a=()
name,rol,salary=employee
final=salary+((salary*10)/100)
a=(name,rol,final)
print(a)
```

### Output

```text
('Arun', 101, 33000.0)
```

---

## 11. Merge Two Lists Alternately

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 76–82)

### Question

Merge two lists by taking one element from each in turn.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[1, 2, 3, 4, 5, 6, 7, 8]
```

### Code

```python
a = [1, 3, 5, 7]
b = [2, 4, 6, 8]
result=[]
for i in range(len(a)):
    result.append(a[i])
    result.append(b[i])
print(result)
```

### Output

```text
[1, 2, 3, 4, 5, 6, 7, 8]
```

---

## 12. Row with the Highest Total

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 85–101)

### Question

Find which row of a marks matrix has the highest total.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
Row : 3
Total : 270
```

### Code

```python
marks = [
    [70, 80, 90],
    [85, 75, 80],
    [90, 95, 85]
]
high=0
row=0

for i in range(len(marks)):
    total=0
    for j in range(len(marks)):
        total+=marks[i][j]
        if total>high:
            high=total
            row=i+1
print("Row :",row)
print("Total :",high)
```

### Output

```text
Row : 3
Total : 270
```

---

## 13. Remove All Occurrences of a Value

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 104–110)

### Question

Remove every occurrence of a target value from a list.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[10, 20, 30, 10]
```

### Code

```python
a = [5, 10, 5, 20, 5, 30, 10]
target = 5
result=[]
for i in a:
    if i!=target:
        result.append(i)
print(result)
```

### Output

```text
[10, 20, 30, 10]
```

---

## 14. Frequency of Each Element

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 114–123)

### Question

Print how many times each distinct value appears in a list.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
4 -> 3
2 -> 3
3 -> 2
5 -> 1
```

### Code

```python
data = [4, 2, 4, 3, 2, 4, 5, 3, 2]
result=[]
for i in data:
    if i not in result:
        count=0
        for j in data:
            if i==j:
                count+=1
        print(i,"->",count)
        result.append(i)
```

### Output

```text
4 -> 3
2 -> 3
3 -> 2
5 -> 1
```

---

## 15. Find Missing Numbers from 1 to 10

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 128–133)

### Question

Print the numbers from 1 to 10 that are missing from a list.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[3, 5, 8, 9]
```

### Code

```python
a = [1, 2, 4, 6, 7, 10]
result=[]
for i in range(1,11):
    if i not in a:
        result.append(i)
print(result)
```

### Output

```text
[3, 5, 8, 9]
```

---

## 16. Leaders in a List

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 137–147)

### Question

Print the leaders: elements that are greater than or equal to every element to their right.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[17, 5, 2]
```

### Code

```python
a = [16, 17, 4, 3, 5, 2]
result=[]
for i in range(len(a)):
    flag=True
    for j in range(i+1,len(a)):
        if a[i]<a[j]:
            flag=False
            break
    if flag:
            result.append(a[i])
print(result)
```

### Output

```text
[17, 5, 2]
```

---

## 17. Move Zeros to the End

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 151–159)

### Question

Move all zeros to the end of a list, keeping the order of the other values.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[5, 3, 8, 2, 9, 0, 0, 0]
```

### Code

```python
a = [0, 5, 0, 3, 8, 0, 2, 9]
result=[]
zero=[]
for i in a:
    if i!=0:
        result.append(i)
    else :
        zero.append(i)
print(result+zero)
```

### Output

```text
[5, 3, 8, 2, 9, 0, 0, 0]
```

---

## 18. Longest Increasing Run

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 163–177)

### Question

Find the longest run of consecutive strictly increasing values in a list.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[1, 2, 3, 4]
```

### Code

```python
a = [1, 2, 3, 1, 2, 3, 4, 0, 5]
current=[a[0]]
long=[a[0]]


for i in range(1,len(a)):
    if a[i]>a[i-1]:
        current.append(a[i])
    else:
        if len(current)> len(long):
            long=current[:]
        current=[a[i]]
if len(current)> len(long):
    long=current[:]
print(long)
```

### Output

```text
[1, 2, 3, 4]
```

---

## 19. Pairs with a Given Sum

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 181–187)

### Question

Print every pair of values in a list that adds up to a target.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
(2, 7)
(3, 6)
```

### Code

```python
a = [2, 7, 11, 15, 3, 6]
target = 9
result=[[],[]]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]+a[j]==target:
            print((a[i],a[j]))
```

### Output

```text
(2, 7)
(3, 6)
```

---

## 20. Rotate a Matrix 90 Degrees Clockwise

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 192–205)

### Question

Rotate a 3 × 3 matrix by 90 degrees clockwise.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[7, 4, 1]
[8, 5, 2]
[9, 6, 3]
```

### Code

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
result=[]
for i in range(len(matrix)):
    row=[]
    for j in range(len(matrix)-1,-1,-1):
        row.append(matrix[j][i])
    result.append(row)
for z in result:
    print(z)
```

### Output

```text
[7, 4, 1]
[8, 5, 2]
[9, 6, 3]
```

---

## 21. Diagonal Difference of a Matrix

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 210–225)

### Question

Find the sums of the primary and secondary diagonals of a square matrix and their absolute difference.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
Primary 18
Secondary 24
Difference 6
```

### Code

```python
matrix = [
    [5, 3, 8],
    [1, 7, 4],
    [9, 2, 6]
]
primary=0
secondary=0
for i in range(len(matrix)):
    primary+=matrix[i][i]
    secondary+=matrix[i][len(matrix)-1-i]
    difference=primary-secondary
if difference<0:
    difference=-difference
print("Primary", primary)
print("Secondary",secondary)
print("Difference",difference)
```

### Output

```text
Primary 18
Secondary 24
Difference 6
```

---

## 22. Transpose of a Matrix

**File:** [`day_un2_2nd_.py`](day_un2_2nd_.py) (lines 227–239)

### Question

Print the transpose of a 2 × 3 matrix (rows become columns).

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
[1, 4]
[2, 5]
[3, 6]
```

### Code

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6]
    
]
result=[]
for i in range(len(matrix)):
    row=[]
    for j in range(len(matrix)):
        row.append(matrix[j][i])
    result.append(row)
for z in result:
    print(z)
```

### Output

```text
[1, 4]
[2, 5]
```

> **Note:** Both loops use `len(matrix)` (2, the number of rows). The outer loop should run over the columns (`len(matrix[0])`, which is 3), so the third column [3, 6] is missing from the output.

---

[⬅ Back to all days](../README.md)
