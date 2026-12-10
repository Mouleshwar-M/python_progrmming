# Day 6 – Strings and Pattern Programs

**Username:** Mouleshwar

Counting, filtering, toggling and reversing strings, plus K and diamond patterns.

**Code files:** [`day_un1.py`](day_un1.py)

Each program below has a question, a sample input, the expected sample output, the code exactly as written in the file, and the output from running that code with the sample input. In the **Output** blocks, the text you type is shown right after each prompt.

## Programs

| No. | Program | File | Lines |
| --- | --- | --- | --- |
| 1 | [Count Vowels and Consonants](#1-count-vowels-and-consonants) | `day_un1.py` | 2–17 |
| 2 | [Print Non-Repeating Characters](#2-print-non-repeating-characters) | `day_un1.py` | 20–29 |
| 3 | [Remove Repeated Characters](#3-remove-repeated-characters) | `day_un1.py` | 32–38 |
| 4 | [Toggle Case Using String Functions](#4-toggle-case-using-string-functions) | `day_un1.py` | 42–48 |
| 5 | [Toggle Case Without String Functions](#5-toggle-case-without-string-functions) | `day_un1.py` | 51–62 |
| 6 | [Initials in Reverse Order](#6-initials-in-reverse-order) | `day_un1.py` | 65–72 |
| 7 | [Reverse Each Word in a Sentence](#7-reverse-each-word-in-a-sentence) | `day_un1.py` | 75–80 |
| 8 | [Longest Word in a Sentence](#8-longest-word-in-a-sentence) | `day_un1.py` | 83–94 |
| 9 | [Most Frequent Character](#9-most-frequent-character) | `day_un1.py` | 98–111 |
| 10 | [Letter K Pattern](#10-letter-k-pattern) | `day_un1.py` | 114–121 |
| 11 | [Hollow Diamond Pattern](#11-hollow-diamond-pattern) | `day_un1.py` | 123–147 |

---

## 1. Count Vowels and Consonants

**File:** [`day_un1.py`](day_un1.py) (lines 2–17)

### Question

Read a string and count its vowels and consonants (ignore spaces and other non-letters).

### Sample Input

```text
Hello World
```

### Sample Output

```text
Hello World
Vowels count: 3
Consonance count: 7
```

### Code

```python
#vowel and consonance counting
s=input()
#a='aeiouAEIOU'
#d=a.strip()
print(s)
v=0
c=0
for i in s:
    if i.isalpha():
        #if i in d :
        if i.lower() in "aeiou":
            v+=1
        else:
            c+=1
print("Vowels count:",v)
print("Consonance count:",c)
```

### Output

```text
Hello World
Hello World
Vowels count: 3
Consonance count: 7
```

---

## 2. Print Non-Repeating Characters

**File:** [`day_un1.py`](day_un1.py) (lines 20–29)

### Question

Read a string and print the characters that appear exactly once.

### Sample Input

```text
swiss
```

### Sample Output

```text
w
i
```

### Code

```python
#to print non repeating charecter
a=input().strip()
for i in range(len(a)):
    c=0
    for j in range(len(a)):
        if a[i]==a[j]:
            c+=1
    if c==1:

        print(a[i])
```

### Output

```text
swiss
w
i
```

---

## 3. Remove Repeated Characters

**File:** [`day_un1.py`](day_un1.py) (lines 32–38)

### Question

Read a string and print it with each character kept only the first time it appears.

### Sample Input

```text
programming
```

### Sample Output

```text
progamin
```

### Code

```python
#to print string without reeating value
s=input().strip()
b=""
for i in s:
    if i not in b:
        b+=i
print(b)
```

### Output

```text
programming
progamin
```

---

## 4. Toggle Case Using String Functions

**File:** [`day_un1.py`](day_un1.py) (lines 42–48)

### Question

Read a string and print each letter with its case flipped, using `isupper()`, `lower()` and `upper()`.

### Sample Input

```text
PyThOn
```

### Sample Output

```text
p
Y
t
H
o
N
```

### Code

```python
#toogle charecter with function
s=input().strip()
for i in s:
    if i.isupper():
        print(i.lower())
    elif i.islower():
        print(i.upper())
```

### Output

```text
PyThOn
p
Y
t
H
o
N
```

---

## 5. Toggle Case Without String Functions

**File:** [`day_un1.py`](day_un1.py) (lines 51–62)

### Question

Read a string and flip the case of each letter using ASCII values (`ord` and `chr`) instead of string methods.

### Sample Input

```text
hello
```

### Sample Output

```text
HELLO
```

### Code

```python
# without function
s=input().strip()
result=""
for i in s:
    if 'a'<= i <='z':
        result+=chr(ord(i)-32)
        
    elif 'A'<=ch<='Z':
        result+=chr(ord(i)+32)
    else:
        result+=i
print(result,end="")
```

### Output

```text
hello
HELLO
```

> **Note:** The second condition compares `ch` instead of `i`, so any character that is not a lowercase letter (a capital letter, a space or a digit) stops the program with `NameError: name 'ch' is not defined`. The sample uses a single lowercase word, which works.

---

## 6. Initials in Reverse Order

**File:** [`day_un1.py`](day_un1.py) (lines 65–72)

### Question

Read a sentence, take the first letter of each word in uppercase followed by a dot, and print the result reversed.

### Sample Input

```text
python is fun
```

### Sample Output

```text
['python', 'is', 'fun']
.F.I.P
```

### Code

```python
#print first letter as uppe case
s=input()
b=s.split()
print(b)
result=''
for i in b:
    result+=(i[0].upper() + ".")
print(result[::-1])
```

### Output

```text
python is fun
['python', 'is', 'fun']
.F.I.P
```

---

## 7. Reverse Each Word in a Sentence

**File:** [`day_un1.py`](day_un1.py) (lines 75–80)

### Question

Read a sentence and print every word reversed, keeping the word order.

### Sample Input

```text
hello world
```

### Sample Output

```text
olleh dlrow
```

### Code

```python
#print reverse word in a sentence
s=input()
b=s.split()
rev=""
for i in b:
    print( i[::-1], end=" ")
```

### Output

```text
hello world
olleh dlrow
```

---

## 8. Longest Word in a Sentence

**File:** [`day_un1.py`](day_un1.py) (lines 83–94)

### Question

Read a sentence and print its longest word.

### Sample Input

```text
I love python programming
```

### Sample Output

```text
['I', 'love', 'python', 'programming']
I love python programming
programming
```

### Code

```python
# to print largest word in a sentence
s=input()
b=s.split()
c=s.strip()
print(b)
print(c)
large=b[0]

for i in b:
        if len(i)> len(large):
           large=i
print(large)        
```

### Output

```text
I love python programming
['I', 'love', 'python', 'programming']
I love python programming
programming
```

---

## 9. Most Frequent Character

**File:** [`day_un1.py`](day_un1.py) (lines 98–111)

### Question

Read a word and print the character that appears most often, with its count.

### Sample Input

```text
success
```

### Sample Output

```text
3 s
```

### Code

```python
#to print non-repeating letter in a word

a=input().strip()
max_c=0
max_ch=''
for i in range(len(a)):
    c=0
    for j in range(len(a)):
        if a[i]==a[j]:
            c+=1
    if c>max_c:
        max_c=c
        max_ch=a[i]
print(max_c,max_ch)
```

### Output

```text
success
3 s
```

> **Note:** The comment in the file says "non-repeating letter", but the code finds the most frequent character.

---

## 10. Letter K Pattern

**File:** [`day_un1.py`](day_un1.py) (lines 114–121)

### Question

Read n and print the letter K with stars on an n × n grid.

### Sample Input

```text
7
```

### Sample Output

```text
*           *
*         *
*       *
*     *
*       *
*         *
*           *
```

### Code

```python
a=int(input())
for i in range (a):
    for j in range (a):
        if((j==0) or ((i+j==a-1)and i<=a//2) or ((i==j)and i>=a//2)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
```

### Output

```text
7
*           *
*         *
*       *
*     *
*       *
*         *
*           *
```

---

## 11. Hollow Diamond Pattern

**File:** [`day_un1.py`](day_un1.py) (lines 123–147)

### Question

Read the number of rows and print a hollow diamond made of stars.

### Sample Input

```text
5
```

### Sample Output

```text
    *
   * *
  *   *
 *     *
*       *
 *     *
  *   *
   * *
    *
```

### Code

```python
n = int(input("Enter the number of rows: "))

# Upper half
for i in range(n):
    for j in range(n-i-1):
        print(" ", end="")

    for j in range(2*i+1):
        if j == 0 or j == 2*i:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# Lower half
for i in range(n-1):
    for j in range(i+1):
        print(" ", end="")

    for j in range(2*(n-i-2)+1):
        if j == 0 or j == 2*(n-i-2):
            print("*", end="")
        else:
            print(" ", end="")
    print()
```

### Output

```text
Enter the number of rows: 5
    *
   * *
  *   *
 *     *
*       *
 *     *
  *   *
   * *
    *
```

---

[⬅ Back to all days](../README.md)
