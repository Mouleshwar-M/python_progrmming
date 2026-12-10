# Day 2 – Operators and Conditions

**Username:** Mouleshwar

Arithmetic, logical, bitwise and identity operators, plus basic number checks.

**Code files:** [`day2_1st.py`](day2_1st.py)

Each program below has a question, a sample input, the expected sample output, the code exactly as written in the file, and the output from running that code with the sample input. In the **Output** blocks, the text you type is shown right after each prompt.

## Programs

| No. | Program | File | Lines |
| --- | --- | --- | --- |
| 1 | [Final Price After Discount](#1-final-price-after-discount) | `day2_1st.py` | 1–7 |
| 2 | [Convert Seconds to Hours, Minutes and Seconds](#2-convert-seconds-to-hours-minutes-and-seconds) | `day2_1st.py` | 9–16 |
| 3 | [Result Based on Marks](#3-result-based-on-marks) | `day2_1st.py` | 20–27 |
| 4 | [Sports Quota Check (incomplete)](#4-sports-quota-check-incomplete) | `day2_1st.py` | 32–34 |
| 5 | [Bank Balance Operations with Assignment Operators](#5-bank-balance-operations-with-assignment-operators) | `day2_1st.py` | 37–51 |
| 6 | [Bitwise and Shift Operators](#6-bitwise-and-shift-operators) | `day2_1st.py` | 53–61 |
| 7 | [Prime Number Check](#7-prime-number-check) | `day2_1st.py` | 64–76 |
| 8 | [Prime Check for Each Digit](#8-prime-check-for-each-digit) | `day2_1st.py` | 79–99 |
| 9 | [Perfect Number](#9-perfect-number) | `day2_1st.py` | 103–112 |
| 10 | [Ugly Number](#10-ugly-number) | `day2_1st.py` | 115–125 |
| 11 | [Check Whether a Number Lies Within a Range](#11-check-whether-a-number-lies-within-a-range) | `day2_1st.py` | 128–131 |
| 12 | [Bitwise AND, OR, XOR Demo](#12-bitwise-and-or-xor-demo) | `day2_1st.py` | 134–142 |
| 13 | [Calculator Using Arithmetic Operators](#13-calculator-using-arithmetic-operators) | `day2_1st.py` | 145–153 |
| 14 | [Swap Two Numbers Using Bitwise XOR](#14-swap-two-numbers-using-bitwise-xor) | `day2_1st.py` | 156–161 |
| 15 | [Identity Operator – Compare Two Lists](#15-identity-operator--compare-two-lists) | `day2_1st.py` | 164–169 |
| 16 | [Check Whether Two Numbers Are Co-prime](#16-check-whether-two-numbers-are-co-prime) | `day2_1st.py` | 171–176 |

---

## 1. Final Price After Discount

**File:** [`day2_1st.py`](day2_1st.py) (lines 1–7)

### Question

Read the price of an item, the quantity and the discount percentage. Print the final amount to pay.

### Sample Input

```text
100
2
10
```

### Sample Output

```text
180.0
```

### Code

```python
a=float(input("Enter the price:"))
b=int(input("Enter the quantity:"))
c=int(input("Enter  the discount :"))

total=(b*a*c)/100
final=(a*b)-total
print(final)
```

### Output

```text
Enter the price:100
Enter the quantity:2
Enter  the discount :10
180.0
```

---

## 2. Convert Seconds to Hours, Minutes and Seconds

**File:** [`day2_1st.py`](day2_1st.py) (lines 9–16)

### Question

Read a total number of seconds and print it as hours, minutes and seconds.

### Sample Input

```text
3725
```

### Sample Output

```text
1 2 5
```

### Code

```python
a=int(input("Enter the total second:"))
hour=a//3600
remainder=a%3600
mini=remainder//60
#remainder=mini%60
sec=remainder%60

print(hour,mini,sec)
```

### Output

```text
Enter the total second:3725
1 2 5
```

---

## 3. Result Based on Marks

**File:** [`day2_1st.py`](day2_1st.py) (lines 20–27)

### Question

Read a student's mark and print Distinction, Pass or Fail.

### Sample Input

```text
95
```

### Sample Output

```text
Distinction
```

### Code

```python
a=int(input("Enetr the mark: "))

if a>90:
    print("Pass")
elif a>40:
    print("Distincrion")
else:
    print("Fail")
```

### Output

```text
Enetr the mark: 95
Pass
```

> **Note:** The two labels are swapped in the code: marks above 90 print "Pass" and marks from 41 to 90 print "Distincrion".

---

## 4. Sports Quota Check (incomplete)

**File:** [`day2_1st.py`](day2_1st.py) (lines 32–34)

### Question

Read a mark and whether the student has a sports medal (YES/NO).

### Sample Input

```text
75
YES
```

### Sample Output

```text
(program incomplete)
```

### Code

```python
mark = int(input())
sport_input=input("DID YOU HAVE MEDEL(YES/NO): ")
sport_medal=sport_input.lower()="YES"
```

### Output

```text
  File "day2_1st.py", line 34
    sport_medal=sport_input.lower()="YES"
SyntaxError: cannot assign to function call
```

> **Note:** `sport_input.lower()="YES"` uses `=` (assignment) instead of `==` (comparison), so Python reports a SyntaxError. The program was left unfinished.

---

## 5. Bank Balance Operations with Assignment Operators

**File:** [`day2_1st.py`](day2_1st.py) (lines 37–51)

### Question

Start with a balance of 1000. Read a deposit, a withdrawal, a multiplier and a divisor, and show the balance after each operation using `+=`, `-=` and `//=`.

### Sample Input

```text
500
300
2
4
```

### Sample Output

```text
After deposite : 1500
After withdraw : 1200
After multiply : 2400
After divided : 300
```

### Code

```python
balance=1000
deposite=int(input())
#def depositeopp:
balance+=deposite
print("After deposite :",balance)
withdraw=int(input("Enter the amount to withdraw :"))
balance-=withdraw
print("After withdraw :",balance)

mult=int(input("Enter the multiply value :"))
print("After multiply :",balance*mult)

div=int(input("Enter the value of divison:"))
balance//=div
print("After divided :",balance)
```

### Output

```text
500
After deposite : 1500
Enter the amount to withdraw :300
After withdraw : 1200
Enter the multiply value :2
After multiply : 2400
Enter the value of divison:4
After divided : 300
```

---

## 6. Bitwise and Shift Operators

**File:** [`day2_1st.py`](day2_1st.py) (lines 53–61)

### Question

Read two numbers and print the binary results of AND, OR, NOT, right shift, left shift and XOR.

### Sample Input

```text
5
2
```

### Sample Output

```text
0b0
0b111
-0b11
0b1
0b10100
0b111
```

### Code

```python
a=int(input("Enter the 1st number"))
b=int(input("Enter the 2nd number:"))

print(bin(a&b))
print(bin(a|b))
print(bin(~b))
print(bin(a>>b))
print(bin(a<<b))
print(bin(a^b))
```

### Output

```text
Enter the 1st number5
Enter the 2nd number:2
0b0
0b111
-0b11
0b1
0b10100
0b111
```

---

## 7. Prime Number Check

**File:** [`day2_1st.py`](day2_1st.py) (lines 64–76)

### Question

Read a number and check whether it is a prime number.

### Sample Input

```text
9
```

### Sample Output

```text
9 is not a prime number
```

### Code

```python
num=int(input())

if num==1:
    print("It is a prime number")
elif num>1:
    for i in range(2,num):
        if num%1==0:
            print(num,"was a prime number!!")
            break
        else:
            print("It is not a prime number")
else:
    print("It is a prime number")
```

### Output

```text
9
9 was a prime number!!
```

> **Note:** `num%1==0` is always True, so every number above 1 is reported as prime (9 here). Testing `num%i==0` inside the loop and printing "prime" only after the loop finishes would fix it. 1 is also reported as prime, though it is not.

---

## 8. Prime Check for Each Digit

**File:** [`day2_1st.py`](day2_1st.py) (lines 79–99)

### Question

Read a number and say, for each of its digits (from the last digit to the first), whether that digit is prime.

### Sample Input

```text
1234
```

### Sample Output

```text
4 is not a prime number
3 is a primr number
2 is a primr number
1 It is not a prime number
```

### Code

```python
num=int(input("Enter the number:"))
z=num
while z>0:
    digit=z%10

    if digit<=1:
        print(digit,"It is not a prime number ")
        

    else :
        istrue=True
        for i in range(2,digit):
            if digit%i==0:
#                print(digit,"It is not a prime number")
                istrue=False
                break
        if istrue:
            print(digit,"is a primr number")
        else:
            print(digit,"is not a prime number")
    z//=10
```

### Output

```text
Enter the number:1234
4 is not a prime number
3 is a primr number
2 is a primr number
1 It is not a prime number
```

---

## 9. Perfect Number

**File:** [`day2_1st.py`](day2_1st.py) (lines 103–112)

### Question

Read a number and check whether it is a perfect number (the sum of its proper factors equals the number).

### Sample Input

```text
28
```

### Sample Output

```text
28 It is a perfect number
```

### Code

```python
a=int(input("Enter the number:"))
sum=0
for i in range(1,a):
    if a%i==0:
        sum+=i
if sum==a:
    print(a,"It is a perfect number")
else:
    print("Not a perfect number")
```

### Output

```text
Enter the number:28
28 It is a perfect number
```

---

## 10. Ugly Number

**File:** [`day2_1st.py`](day2_1st.py) (lines 115–125)

### Question

Read a number and check whether it is an ugly number (its only prime factors are 2, 3 and 5).

### Sample Input

```text
7
```

### Sample Output

```text
7 is not a ugly number
```

### Code

```python
a= int(input())
temp=a
flag=False
for i in [2,3,5]:
    while temp%i==0:
        flag=True
if flag:
    print(temp,"is a ugly number")
else:
    print(temp,"is not a ugly number")
```

### Output

```text
7
7 is not a ugly number
```

> **Note:** For a number that is divisible by 2, 3 or 5 (such as 6) the `while temp%i==0` loop never divides `temp`, so it runs forever. Adding `temp//=i` inside the loop, and checking `temp==1` at the end, would fix it. The sample uses 7, which finishes.

---

## 11. Check Whether a Number Lies Within a Range

**File:** [`day2_1st.py`](day2_1st.py) (lines 128–131)

### Question

Read an integer and a range's upper and lower limits. Check whether the number lies within the range using logical operators.

### Sample Input

```text
4
5
1
```

### Sample Output

```text
True
```

### Code

```python
a=int(input())
u=int(input("Upper"))
c=int(input("lower"))
print(["False","True"][a<u and a>c])
```

### Output

```text
4
Upper5
lower1
True
```

---

## 12. Bitwise AND, OR, XOR Demo

**File:** [`day2_1st.py`](day2_1st.py) (lines 134–142)

### Question

Read two integers and show the bitwise AND (&), OR (|) and XOR (^) results in binary and as integers.

### Sample Input

```text
12
15
```

### Sample Output

```text
ANDin binary 0b1100
OR in binary 0b1111
XOR in binary 0b11
AND in integer 12
OR in integer 15
XOR in integer 3
```

### Code

```python
a=int(input("Enter the 1st number :"))
b=int(input("Enter the 2nd number :"))
print("ANDin binary",bin(a&b))
print("OR in binary",bin(a|b))
print("XOR in binary",bin(a^b))
print("AND in integer",int(a&b))
print("OR in integer",int(a|b))
print("XOR in integer",int(a^b))
```

### Output

```text
Enter the 1st number :12
Enter the 2nd number :15
ANDin binary 0b1100
OR in binary 0b1111
XOR in binary 0b11
AND in integer 12
OR in integer 15
XOR in integer 3
```

---

## 13. Calculator Using Arithmetic Operators

**File:** [`day2_1st.py`](day2_1st.py) (lines 145–153)

### Question

Read two numbers and perform addition, subtraction, multiplication, division, floor division, modulus and exponentiation.

### Sample Input

```text
6
3
```

### Sample Output

```text
Addition 9
Subtraction: 3
Multiplication: 18
Division: 2.0
Floor division: 2
Modulus: 0
Exponentioal: 216
```

### Code

```python
a=int(input("Enter the 1st number:"))
b=int(input("Enter the 2nd number:"))
print("Addition",(a+b))
print("Subtraction:",(a-b))
print("Multiplication:",(a*b))
print("Division:",(a/b))
print("Floor division:",(a//b))
print("Modulus:",(a%b))
print("Exponentioal:",(a**b))
```

### Output

```text
Enter the 1st number:6
Enter the 2nd number:3
Addition 9
Subtraction: 3
Multiplication: 18
Division: 2.0
Floor division: 2
Modulus: 0
Exponentioal: 216
```

---

## 14. Swap Two Numbers Using Bitwise XOR

**File:** [`day2_1st.py`](day2_1st.py) (lines 156–161)

### Question

Read two integers and swap their values without a temporary variable, using only the XOR (^) operator.

### Sample Input

```text
12
23
```

### Sample Output

```text
23 12
```

### Code

```python
a=int(input())
b=int(input())
a=a^b
b=a^b
a=a^b
print(a,b)
```

### Output

```text
12
23
23 12
```

---

## 15. Identity Operator – Compare Two Lists

**File:** [`day2_1st.py`](day2_1st.py) (lines 164–169)

### Question

Create two lists with the same elements and compare them with `is`, `is not` and `==` to show the difference between identity and equality.

### Sample Input

No input needed: the values are written in the code.

### Sample Output

```text
False
True
True
```

### Code

```python
a=[1,2,3,4]
b=[1,2,3,4]
print(a is b)
print(a is not b)
print(a == b)
```

### Output

```text
False
True
True
```

---

## 16. Check Whether Two Numbers Are Co-prime

**File:** [`day2_1st.py`](day2_1st.py) (lines 171–176)

### Question

Read two positive integers and check whether they are co-prime (their GCD is 1), using the modulus operator to find the GCD.

### Sample Input

```text
8
15
```

### Sample Output

```text
True
```

### Code

```python
a=int(input("1st number:"))
b=int(input("2nd number:"))
x,y=a,b
while y!=0:
    x,y=y,x%y
print(x==1)
```

### Output

```text
1st number:8
2nd number:15
True
```

---

[⬅ Back to all days](../README.md)
