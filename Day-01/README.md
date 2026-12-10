# Day 1 – Python Basics: Number Logic

**Username:** Mouleshwar

Armstrong numbers, common factors and swapping values.

**Code files:** [`1st.py`](1st.py), [`2nd.py`](2nd.py), [`3rd.py`](3rd.py)

Each program below has a question, a sample input, the expected sample output, the code exactly as written in the file, and the output from running that code with the sample input. In the **Output** blocks, the text you type is shown right after each prompt.

## Programs

| No. | Program | File | Lines |
| --- | --- | --- | --- |
| 1 | [Armstrong Number](#1-armstrong-number) | `1st.py` | 1–19 |
| 2 | [Common Factors of Two Numbers](#2-common-factors-of-two-numbers) | `2nd.py` | 1–10 |
| 3 | [Swapping Adjacent Values in a List](#3-swapping-adjacent-values-in-a-list) | `3rd.py` | 1–16 |

---

## 1. Armstrong Number

**File:** [`1st.py`](1st.py) (lines 1–19)

### Question

Read a number and check whether it is an Armstrong number (the sum of the cubes of its digits equals the number). Print each digit, the sum of cubes and the result.

### Sample Input

```text
153
```

### Sample Output

```text
3
5
1
153
It is Amstrong number
```

### Code

```python
a=int(input())
z=a
#b=input()
c=0
while a>0:
     digit=a%10
     b=digit*digit*digit
     c+=b
     a=a//10
     print(digit)

print(c)     
     


if c==z:
    print("It is Amstrong number")
else:
    print("NOT")
```

### Output

```text
153
3
5
1
153
It is Amstrong number
```

---

## 2. Common Factors of Two Numbers

**File:** [`2nd.py`](2nd.py) (lines 1–10)

### Question

Read two numbers a and b and print the factors they have in common.

### Sample Input

```text
12
18
```

### Sample Output

```text
1
2
3
6
```

### Code

```python
a= int(input())
b= int(input())
c=0
count = 0
for i in range(1,a):
    if a%i==0 & b%i==0 :
        count+=1
        c=i
        print(i)
        #print(max(c))
```

### Output

```text
12
18
1
2
3
4
6
```

> **Note:** Python reads `a%i==0 & b%i==0` as a chained comparison where `0 & b%i` is always 0, so the check only tests `a%i==0`. That is why 4 (a factor of 12 but not 18) is printed, and the loop `range(1, a)` also skips `a` itself. Writing `a%i==0 and b%i==0` with `range(1, min(a, b)+1)` would print only the common factors.

---

## 3. Swapping Adjacent Values in a List

**File:** [`3rd.py`](3rd.py) (lines 1–16)

### Question

Swap every pair of neighbouring values in a list of 12 elements (index 0 with 1, 2 with 3, and so on) using a temporary variable.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
(for z = [1, 2, ..., 12])
[2, 1, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11]
```

### Code

```python
int z[12]
for i in range(len(z))
j=1
i=0
temp=0

for i in range(0,len(z)-1,2):
  
   print(j)
   temp=z[i]
   z[i]=z[i+1]
   z[i+1]=temp

       
   print(z)
```

### Output

```text
  File "3rd.py", line 1
    int z[12]
SyntaxError: invalid syntax
```

> **Note:** This file is written partly in C syntax (`int z[12]`) and the `for` line has no colon or body, so Python stops with a SyntaxError before running. It is kept as written, as the first draft of the swapping logic.

---

[⬅ Back to all days](../README.md)
