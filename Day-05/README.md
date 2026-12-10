# Day 5 – Nested Loops: Alphabet Star Patterns

**Username:** Mouleshwar

Printing capital letters with stars using nested loops and conditions.

**Code files:** [`day5_1st_.py`](day5_1st_.py), [`alphabets_A_to_Z.py`](alphabets_A_to_Z.py)

Each program below has a question, a sample input, the expected sample output, the code exactly as written in the file, and the output from running that code with the sample input. In the **Output** blocks, the text you type is shown right after each prompt.

## Programs

| No. | Program | File | Lines |
| --- | --- | --- | --- |
| 1 | [Number Pattern with Dashes](#1-number-pattern-with-dashes) | `day5_1st_.py` | 2–6 |
| 2 | [Letter A in Stars](#2-letter-a-in-stars) | `day5_1st_.py` | 9–17 |
| 3 | [Letter B in Stars](#3-letter-b-in-stars) | `day5_1st_.py` | 20–28 |
| 4 | [Letter C in Stars](#4-letter-c-in-stars) | `day5_1st_.py` | 31–39 |
| 5 | [Letter D in Stars](#5-letter-d-in-stars) | `day5_1st_.py` | 42–50 |
| 6 | [Letter E in Stars](#6-letter-e-in-stars) | `day5_1st_.py` | 53–61 |
| 7 | [Letter F in Stars](#7-letter-f-in-stars) | `day5_1st_.py` | 64–72 |
| 8 | [Letter G in Stars](#8-letter-g-in-stars) | `day5_1st_.py` | 75–84 |
| 9 | [Letter H in Stars](#9-letter-h-in-stars) | `day5_1st_.py` | 87–97 |
| 10 | [Letter I in Stars](#10-letter-i-in-stars) | `day5_1st_.py` | 100–110 |
| 11 | [Letter J in Stars](#11-letter-j-in-stars) | `day5_1st_.py` | 113–121 |
| 12 | [Letter K in Stars](#12-letter-k-in-stars) | `day5_1st_.py` | 124–132 |
| 13 | [Letter L in Stars](#13-letter-l-in-stars) | `day5_1st_.py` | 134–144 |
| 14 | [All Letters A to Z Using a Pattern Dictionary](#14-all-letters-a-to-z-using-a-pattern-dictionary) | `alphabets_A_to_Z.py` | 1–46 |

---

## 1. Number Pattern with Dashes

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 2–6)

### Question

Read n. In row i, print the numbers 0 to i-1, each followed by a dash.

### Sample Input

```text
5
```

### Sample Output

```text

0-
0-1-
0-1-2-
0-1-2-3-
```

### Code

```python
n=int(input("Enter the number of element:"))
for i in range(0,n):
    for j in range(i):
        print(j,end="-")
    print()
```

### Output

```text
Enter the number of element:5

0-
0-1-
0-1-2-
0-1-2-3-
```

---

## 2. Letter A in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 9–17)

### Question

Read the size n and print the capital letter A on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
  * * * * *
*           *
*           *
* * * * * * *
*           *
*           *
*           *
```

### Code

```python
#A printing
n=int(input())
for i in range(n):
    for j in range(n):
        if ((j == 0 or j == n-1) and i != 0) or (i == 0 and j != 0 and j != n-1) or i == n//2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
  * * * * *
*           *
*           *
* * * * * * *
*           *
*           *
*           *
```

---

## 3. Letter B in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 20–28)

### Question

Read the size n and print the capital letter B on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
* * * * * *
*           *
*           *
* * * * * *
*           *
*           *
* * * * * *
```

### Code

```python
#B printing
n=int(input())
for i in range(n):
    for j in range(n):
        if((j==0)or((i==0 or i==n//2 or i==n-1) and j<n-1)or(j==n-1 and i!=0 and i!=n-1 and i!=n//2)):  
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
* * * * * *
*           *
*           *
* * * * * *
*           *
*           *
* * * * * *
```

---

## 4. Letter C in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 31–39)

### Question

Read the size n and print the capital letter C on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
  * * * * * *
*
*
*
*
*
  * * * * * *
```

### Code

```python
#c letter
n=int(input())
for i in range(n):
    for j in range(n):
        if(((i==0 or i==n-1)and j>0)or(j==0 and i!=0 and i!=n-1)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
  * * * * * *
*
*
*
*
*
  * * * * * *
```

---

## 5. Letter D in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 42–50)

### Question

Read the size n and print the capital letter D on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
* * * * * *
*           *
*           *
*           *
*           *
*           *
* * * * * *
```

### Code

```python
#d letter   
n=int(input())
for i in range(n):
    for j in range(n):
        if(((i==0 or i==n-1) and j!=n-1) or ((0<i<n-1)and j==n-1 and i!=0 and i!=n-1) or  (j==0)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
* * * * * *
*           *
*           *
*           *
*           *
*           *
* * * * * *
```

---

## 6. Letter E in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 53–61)

### Question

Read the size n and print the capital letter E on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
* * * * * * *
*
*
* * * * * * *
*
*
* * * * * * *
```

### Code

```python
#E letter
n=int(input())
for i in range(n):
    for j in range(n):
        if((j==0) or (i==0 or i==n//2 or i==n-1)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
* * * * * * *
*
*
* * * * * * *
*
*
* * * * * * *
```

---

## 7. Letter F in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 64–72)

### Question

Read the size n and print the capital letter F on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
* * * * * * *
*
*
* * * * * * *
*
*
*
```

### Code

```python
#F letter
n=int(input())
for i in range(n):
    for j in range(n):
        if((j==0) or (i==0 or i==n//2 )):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
* * * * * * *
*
*
* * * * * * *
*
*
*
```

---

## 8. Letter G in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 75–84)

### Question

Read the size n and print the capital letter G on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
  * * * * * *
*
*
*     * * * *
*           *
*           *
  * * * * *
```

### Code

```python
#G letter

n=int(input())
for i in range(n):
    for j in range(n):
        if(((i==0 or (i==n-1) and j!=n-1)and j!=0 ) or ((i!=0 and i!=n-1)and j==0)or ((n//3< j <n)and i==n//2)or(j==n-1 and (n//2<i<n-1))):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
  * * * * * *
*
*
*     * * * *
*           *
*           *
  * * * * *
```

---

## 9. Letter H in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 87–97)

### Question

Read the size n and print the capital letter H on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
*           *
*           *
*           *
* * * * * * *
*           *
*           *
*           *
```

### Code

```python
#H letter

n=int(input())

for i in range(n):
    for j in range(n):
        if((j==0 )or( j==n-1)or(i==n//2)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
*           *
*           *
*           *
* * * * * * *
*           *
*           *
*           *
```

---

## 10. Letter I in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 100–110)

### Question

Read the size n and print the capital letter I on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
* * * * * * *
      *
      *
      *
      *
      *
* * * * * * *
```

### Code

```python
# I letter

n=int(input())

for i in range(n):
    for j in range(n):
        if((i==0 or i==n-1) or (j==n//2)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
* * * * * * *
      *
      *
      *
      *
      *
* * * * * * *
```

---

## 11. Letter J in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 113–121)

### Question

Read the size n and print the capital letter J on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
* * * * * * *
          *
          *
          *
          *
*         *
  * * * * *
```

### Code

```python
#J letter
n=int(input())
for i in range(n):
    for j in range(n):
        if((i==0)or((j==n//1.2)and 0<i<n//1.1)or((i==n-1)and n/9<j<n/1.3 )or(j==0)and n/1.5<i<n-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
* * * * * * *
          *
          *
          *
          *
*         *
  * * * * *
```

> **Note:** The conditions use decimal divisions such as `n//1.2` and `n/1.3`, so the shape depends on n. It looks right for n = 7; other sizes may need different numbers.

---

## 12. Letter K in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 124–132)

### Question

Read the size n and print the capital letter K on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
*
*           *
*         *
*     *
*       *
*         *
*           *
```

### Code

```python
#k letter
n=int(input())
for i in range(n):
    for j in range(n):
        if((j==0)or((i+j==n)and i<n//2)or((i==j)and i>=n//2)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
*
*           *
*         *
*     *
*       *
*         *
*           *
```

> **Note:** The arm condition `i+j==n` puts the top arm one column past the grid, so the first row shows only the left column for most sizes.

---

## 13. Letter L in Stars

**File:** [`day5_1st_.py`](day5_1st_.py) (lines 134–144)

### Question

Read the size n and print the capital letter L on an n × n grid of stars using nested loops and an if condition.

### Sample Input

```text
7
```

### Sample Output

```text
*
*
*
*
*
*
* * * * * * *
```

### Code

```python
# L letter


n=int(input())
for i in range(n):
    for j in range(n):
        if((i==n-1 or j==0)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
*
*
*
*
*
*
* * * * * * *
```

---

## 14. All Letters A to Z Using a Pattern Dictionary

**File:** [`alphabets_A_to_Z.py`](alphabets_A_to_Z.py) (lines 1–46)

### Question

Print every capital letter from A to Z with stars. Each letter is stored as 7 rows of 5 characters, where # means a star and . means a space.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
A
  * * *
*       *
*       *
* * * * *
*       *
*       *
*       *

B
* * * *
*       *
*       *
* * * *
*       *
*       *
* * * *

C
  * * * *
*
*
*
*
*
  * * * *

D
* * * *
*       *
*       *
*       *
*       *
*       *
* * * *

E
* * * * *
*
*
* * * *
*
*
* * * * *

F
* * * * *
*
*
* * * *
*
*
*

G
  * * * *
*
*
*   * * *
*       *
*       *
  * * *

H
*       *
*       *
*       *
* * * * *
*       *
*       *
*       *

I
* * * * *
    *
    *
    *
    *
    *
* * * * *

J
    * * *
      *
      *
      *
      *
*     *
  * *

K
*       *
*     *
*   *
* *
*   *
*     *
*       *

L
*
*
*
*
*
*
* * * * *

M
*       *
* *   * *
*   *   *
*   *   *
*       *
*       *
*       *

N
*       *
* *     *
* *     *
*   *   *
*     * *
*     * *
*       *

O
  * * *
*       *
*       *
*       *
*       *
*       *
  * * *

P
* * * *
*       *
*       *
* * * *
*
*
*

Q
  * * *
*       *
*       *
*       *
*   *   *
*     *
  * *   *

R
* * * *
*       *
*       *
* * * *
*   *
*     *
*       *

S
  * * * *
*
*
  * * *
        *
        *
* * * *

T
* * * * *
    *
    *
    *
    *
    *
    *

U
*       *
*       *
*       *
*       *
*       *
*       *
  * * *

V
*       *
*       *
*       *
*       *
  *   *
  *   *
    *

W
*       *
*       *
*       *
*   *   *
*   *   *
* *   * *
*       *

X
*       *
  *   *
    *
    *
    *
  *   *
*       *

Y
*       *
  *   *
    *
    *
    *
    *
    *

Z
* * * * *
        *
      *
    *
  *
*
* * * * *
```

### Code

```python
patterns = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "G": [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", ".#.#.", "..#..", "..#..", "..#..", ".#.#.", "#...#"],
    "Y": ["#...#", ".#.#.", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"]
}

for letter, rows in patterns.items():
    print(letter)
    for row in rows:
        for pixel in row:
            if pixel == "#":
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
    print()  # blank line between letters
```

### Output

```text
A
  * * *
*       *
*       *
* * * * *
*       *
*       *
*       *

B
* * * *
*       *
*       *
* * * *
*       *
*       *
* * * *

C
  * * * *
*
*
*
*
*
  * * * *

D
* * * *
*       *
*       *
*       *
*       *
*       *
* * * *

E
* * * * *
*
*
* * * *
*
*
* * * * *

F
* * * * *
*
*
* * * *
*
*
*

G
  * * * *
*
*
*   * * *
*       *
*       *
  * * *

H
*       *
*       *
*       *
* * * * *
*       *
*       *
*       *

I
* * * * *
    *
    *
    *
    *
    *
* * * * *

J
    * * *
      *
      *
      *
      *
*     *
  * *

K
*       *
*     *
*   *
* *
*   *
*     *
*       *

L
*
*
*
*
*
*
* * * * *

M
*       *
* *   * *
*   *   *
*   *   *
*       *
*       *
*       *

N
*       *
* *     *
* *     *
*   *   *
*     * *
*     * *
*       *

O
  * * *
*       *
*       *
*       *
*       *
*       *
  * * *

P
* * * *
*       *
*       *
* * * *
*
*
*

Q
  * * *
*       *
*       *
*       *
*   *   *
*     *
  * *   *

R
* * * *
*       *
*       *
* * * *
*   *
*     *
*       *

S
  * * * *
*
*
  * * *
        *
        *
* * * *

T
* * * * *
    *
    *
    *
    *
    *
    *

U
*       *
*       *
*       *
*       *
*       *
*       *
  * * *

V
*       *
*       *
*       *
*       *
  *   *
  *   *
    *

W
*       *
*       *
*       *
*   *   *
*   *   *
* *   * *
*       *

X
*       *
  *   *
    *
    *
    *
  *   *
*       *

Y
*       *
  *   *
    *
    *
    *
    *
    *

Z
* * * * *
        *
      *
    *
  *
*
* * * * *
```

---

[⬅ Back to all days](../README.md)
