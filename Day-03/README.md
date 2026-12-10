# Day 3 – Conditional Logic and Real-World Problems

**Username:** Mouleshwar

Bills, discounts, eligibility checks and special numbers.

**Code files:** [`day3.py`](day3.py), [`3rd_day.py`](3rd_day.py), [`3rd_day_problem1.py`](3rd_day_problem1.py)

Each program below has a question, a sample input, the expected sample output, the code exactly as written in the file, and the output from running that code with the sample input. In the **Output** blocks, the text you type is shown right after each prompt.

## Programs

| No. | Program | File | Lines |
| --- | --- | --- | --- |
| 1 | [Neon Number](#1-neon-number) | `day3.py` | 2–12 |
| 2 | [Fibonacci Series](#2-fibonacci-series) | `day3.py` | 15–19 |
| 3 | [Movie Ticket Price by Age](#3-movie-ticket-price-by-age) | `day3.py` | 23–26 |
| 4 | [Employee Salary Hike by Experience](#4-employee-salary-hike-by-experience) | `day3.py` | 29–36 |
| 5 | [Water Bill with Slabs](#5-water-bill-with-slabs) | `day3.py` | 39–42 |
| 6 | [Mobile Recharge Bonus Data](#6-mobile-recharge-bonus-data) | `day3.py` | 45–50 |
| 7 | [Special Insurance Discount](#7-special-insurance-discount) | `day3.py` | 53–60 |
| 8 | [Parking Charges](#8-parking-charges) | `day3.py` | 64–67 |
| 9 | [Pass or Fail by Average](#9-pass-or-fail-by-average) | `day3.py` | 70–75 |
| 10 | [Electricity Usage Category](#10-electricity-usage-category) | `day3.py` | 78–81 |
| 11 | [Library Membership Eligibility](#11-library-membership-eligibility) | `day3.py` | 83–88 |
| 12 | [ATM Withdrawal in Multiples of 500](#12-atm-withdrawal-in-multiples-of-500) | `3rd_day.py` | 2–11 |
| 13 | [Scholarship Eligibility](#13-scholarship-eligibility) | `3rd_day.py` | 14–18 |
| 14 | [Login Check](#14-login-check) | `3rd_day.py` | 21–25 |
| 15 | [Bill Discount by Amount](#15-bill-discount-by-amount) | `3rd_day.py` | 28–31 |
| 16 | [Seconds to Hours, Minutes and Seconds](#16-seconds-to-hours-minutes-and-seconds) | `3rd_day.py` | 34–39 |
| 17 | [Promotion Eligibility](#17-promotion-eligibility) | `3rd_day.py` | 42–45 |
| 18 | [Sum of First and Last Digit](#18-sum-of-first-and-last-digit) | `3rd_day.py` | 48–52 |
| 19 | [Free Shipping Eligibility](#19-free-shipping-eligibility) | `3rd_day.py` | 55–57 |
| 20 | [Interest Eligibility](#20-interest-eligibility) | `3rd_day.py` | 60–63 |
| 21 | [Electricity Bill with Slabs](#21-electricity-bill-with-slabs) | `3rd_day.py` | 66–67 |
| 22 | [Spy Number](#22-spy-number) | `3rd_day.py` | 71–80 |
| 23 | [Strong Number](#23-strong-number) | `3rd_day.py` | 83–96 |
| 24 | [Harshad Number](#24-harshad-number) | `3rd_day.py` | 100–107 |
| 25 | [Palindrome Number](#25-palindrome-number) | `3rd_day.py` | 111–121 |
| 26 | [Discount on Price](#26-discount-on-price) | `3rd_day_problem1.py` | 2–6 |
| 27 | [Student Grade from Five Subjects](#27-student-grade-from-five-subjects) | `3rd_day_problem1.py` | 9–13 |
| 28 | [ATM Withdrawal Rules](#28-atm-withdrawal-rules) | `3rd_day_problem1.py` | 16–21 |

---

## 1. Neon Number

**File:** [`day3.py`](day3.py) (lines 2–12)

### Question

Read a number and check whether the sum of the digits of its square equals the number (for example 9 → 81 → 8 + 1 = 9).

### Sample Input

```text
9
```

### Sample Output

```text
YES
```

### Code

```python
a=int(input())
square=a*a
sum=0
while square>0:
    digit=square%10
    sum+=digit
    square//=10
    

result="YES" if sum==a else "NO"
print(result)
```

### Output

```text
9
YES
```

---

## 2. Fibonacci Series

**File:** [`day3.py`](day3.py) (lines 15–19)

### Question

Read n and print the first n terms of the Fibonacci series.

### Sample Input

```text
7
```

### Sample Output

```text
0 1 1 2 3 5 8
```

### Code

```python
a=int(input())
b,c=0,1
for _ in range(a):
    print(b,end=" ")
    b,c=c,b+c
```

### Output

```text
7
0 1 1 2 3 5 8
```

---

## 3. Movie Ticket Price by Age

**File:** [`day3.py`](day3.py) (lines 23–26)

### Question

Read a person's age and print the ticket price: 100 for age 12 or below, 200 for ages 13 to 58, and 150 for seniors.

### Sample Input

```text
25
```

### Sample Output

```text
THE FINAL PRICE : 200
```

### Code

```python
#MOVIE BOOKING
age=int(input("Enter the age:"))
price=max(((age<=12)*100 ),(age>12 and age<59)*200,(age>60)*150)
print("THE FINAL PRICE :",price)
```

### Output

```text
Enter the age:25
THE FINAL PRICE : 200
```

> **Note:** Ages 59 and 60 match none of the conditions, so they print a price of 0.

---

## 4. Employee Salary Hike by Experience

**File:** [`day3.py`](day3.py) (lines 29–36)

### Question

Read an employee's years of experience and salary. Apply a hike of 5% (3–5 years), 10% (7–9 years) or 15% (over 10 years) and print the final salary.

### Sample Input

```text
4
30000
```

### Sample Output

```text
Final Salary: 31500.0
```

### Code

```python
#EMPLOYEE SALARY
exp=int(input("Enter the age :"))

salary=float(input("Enter the salary :"))

final=max((exp<2)*salary,(exp<=5 and exp>2)*(salary*1.05),(exp<10 and exp>6)*(salary*1.10),(exp>10)*(salary*1.15))

print("Final Salary:",final)
```

### Output

```text
Enter the age :4
Enter the salary :30000
Final Salary: 31500.0
```

> **Note:** The first prompt says "age" but the value is used as experience. Experience of exactly 2, 6 or 10 years matches no condition and gives 0.

---

## 5. Water Bill with Slabs

**File:** [`day3.py`](day3.py) (lines 39–42)

### Question

Read the units used. Charge 2 per unit for the first 50, 3 per unit for the next 50 and 5 per unit above 100. Print the final bill.

### Sample Input

```text
120
```

### Sample Output

```text
FINAL BILL AMOUNT: 350
```

### Code

```python
#water bill
a=int(input("Enter The Bill Amount:"))
final=min(a,50)*2+min(max(a-50,0),50)*3+ max((a-100),0)*5
print("FINAL BILL AMOUNT:",final)
```

### Output

```text
Enter The Bill Amount:120
FINAL BILL AMOUNT: 350
```

---

## 6. Mobile Recharge Bonus Data

**File:** [`day3.py`](day3.py) (lines 45–50)

### Question

Read a recharge plan amount and print the bonus data: 1 GB for 200–398, 3 GB for 401–598 and 5 GB above 600.

### Sample Input

```text
499
```

### Sample Output

```text
ADDITIONAL 3 GB
```

### Code

```python
#mobile recharge

data=int(input("Enter your recharge paln :"))
final=max((data<199)*0,(data>199 and data<399)*1,(data<599 and data>400)*3,(data>600)*5)

print("ADDITIONAL",final,"GB")
```

### Output

```text
Enter your recharge paln :499
ADDITIONAL 3 GB
```

---

## 7. Special Insurance Discount

**File:** [`day3.py`](day3.py) (lines 53–60)

### Question

Read the vehicle's age, whether it had an accident (YES/NO) and the licence issue year. Print whether a special discount applies.

### Sample Input

```text
3
YES
2020
```

### Sample Output

```text
SPECIAL DISCOUNT
```

### Code

```python
#licence problem

age=int(input("Enter the age of vehicle :"))
acc=input("Enter wether your vehicle face any accident(YES/NO):")
id=int(input("Enter the licence issued year :"))
current_year=2026-id
final=(age<5 and acc=="YES" and current_year<=10)
print(["NOT SPECIAL DISCOUNT","SPECIAL DISCOUNT"][final])
```

### Output

```text
Enter the age of vehicle :3
Enter wether your vehicle face any accident(YES/NO):YES
Enter the licence issued year :2020
SPECIAL DISCOUNT
```

> **Note:** As written, the discount is given when the answer is YES (had an accident). A discount for accident-free vehicles would compare with "NO".

---

## 8. Parking Charges

**File:** [`day3.py`](day3.py) (lines 64–67)

### Question

Read the parking duration in hours. Charge 30 per hour for the first 2 hours, 20 per hour for the next 3 hours and 15 per hour after that.

### Sample Input

```text
7
```

### Sample Output

```text
FINAL AMMOUNT: 150 for 7 DURSTION
```

### Code

```python
#parking charge
time=int(input("Enter The Duration OF Parking(hour):"))
final=min(time,2)*30+min(max(time-2,0),3)*20 + max(time-5,0)*15
print("FINAL AMMOUNT:",final,"for",time,"DURSTION")
```

### Output

```text
Enter The Duration OF Parking(hour):7
FINAL AMMOUNT: 150 for 7 DURSTION
```

---

## 9. Pass or Fail by Average

**File:** [`day3.py`](day3.py) (lines 70–75)

### Question

Read marks for three subjects. The student passes if every subject is above 40 and the average is at least 50.

### Sample Input

```text
60
70
80
```

### Sample Output

```text
(70.0, 'PASS')
```

### Code

```python
#average
s1=int(input("Enter Subject 1:"))
s2=int(input("Enter Subject 2:"))
s3=int(input("Enter Subject 3:"))
avg=(s1+s2+s3)/3
print(["FAIL",(avg,"PASS")][s1>40 and s2>40 and s3>40 and avg>=50])
```

### Output

```text
Enter Subject 1:60
Enter Subject 2:70
Enter Subject 3:80
(70.0, 'PASS')
```

---

## 10. Electricity Usage Category

**File:** [`day3.py`](day3.py) (lines 78–81)

### Question

Read units consumed and print NORMAL (below 100), MODERATE (101–299), HIGH (302–499) or CRITICAL (above 500) usage.

### Sample Input

```text
250
```

### Sample Output

```text
MODERATE USAGE
```

### Code

```python
#electricity powe usage
unit=int(input("Enter the units:"))
final=max((unit<100)*"NORMAL USAGE",(unit>100 and unit<300)*"MODERATE USAGE",(unit>301 and unit<500)*"high usage",(unit>500)*"CRITICAL USAGE")
print(final)
```

### Output

```text
Enter the units:250
MODERATE USAGE
```

---

## 11. Library Membership Eligibility

**File:** [`day3.py`](day3.py) (lines 83–88)

### Question

Read age, ID and whether the member has an unpaid fine. A member is eligible if older than 18, the ID is 121212 and there is no fine.

### Sample Input

```text
20
121212
NO
```

### Sample Output

```text
Elligible
```

### Code

```python
#library usage
age=int(input("Enter Your Age:"))
id=int(input("Enter your id :"))
fee=input("Did you have any Fine amount(YES/NO)? :")

print(["Not Elligible","Elligible"][age>18 and id==121212 and fee=="NO"])
```

### Output

```text
Enter Your Age:20
Enter your id :121212
Did you have any Fine amount(YES/NO)? :NO
Elligible
```

---

## 12. ATM Withdrawal in Multiples of 500

**File:** [`3rd_day.py`](3rd_day.py) (lines 2–11)

### Question

Start with a balance of 10000. Allow a withdrawal only in multiples of 500 and print the remaining balance.

### Sample Input

```text
2000
```

### Sample Output

```text
Withdraw ammount : 8000.0
```

### Code

```python
balance=10000
withdraw=float(input("Enter the witgdraw ammount:"))
while balance>0:
    if withdraw%500==0:
        balance-=withdraw
        print("Withdraw ammount :",balance)
        break
    else:
        print("Please Enter multipe of 500/-")
        break
```

### Output

```text
Enter the witgdraw ammount:2000
Withdraw ammount : 8000.0
```

---

## 13. Scholarship Eligibility

**File:** [`3rd_day.py`](3rd_day.py) (lines 14–18)

### Question

Read maths and science marks. Grant the scholarship if both are at least 80 and the average is at least 85.

### Sample Input

```text
90
85
```

### Sample Output

```text
Scholarship is granted
```

### Code

```python
maths=int(input("Maths mark:"))
science=int(input("Science mark:"))
avg=(maths+science)/2
result="Scholarship is granted" if (maths>=80 and science>=80 and avg>=85) else "Not elligible"
print(result)
```

### Output

```text
Maths mark:90
Science mark:85
Scholarship is granted
```

---

## 14. Login Check

**File:** [`3rd_day.py`](3rd_day.py) (lines 21–25)

### Question

Read a password and username on one line and check them against the stored values.

### Sample Input

```text
Mouly MOULESHWAR
```

### Sample Output

```text
Login successfully
```

### Code

```python
password="Mouly"
username="MOULESHWAR"
pass1, username1=map(str, input("Enter the password and username:").split())
result= "Login successfully" if password==pass1 and username==username1 else "VERIFY USERNAME AND PASSWORD"
print(result)
```

### Output

```text
Enter the password and username:Mouly MOULESHWAR
Login successfully
```

---

## 15. Bill Discount by Amount

**File:** [`3rd_day.py`](3rd_day.py) (lines 28–31)

### Question

Read a bill amount and apply a 20% discount above 10000, 10% above 5000 or 5% above 2000. Print the final amount.

### Sample Input

```text
6000
```

### Sample Output

```text
5400.0
```

### Code

```python
amount=float(input("Enter the final bill amount:"))
discount=max(20*(amount>10000),10*(amount>5000),5*(amount>2000))
final=amount-((amount-discount)/100)
print(final)
```

### Output

```text
Enter the final bill amount:6000
5940.1
```

> **Note:** The final line computes `amount-((amount-discount)/100)` instead of `amount-(amount*discount/100)`, so 6000 gives 5940.1 instead of 5400.

---

## 16. Seconds to Hours, Minutes and Seconds

**File:** [`3rd_day.py`](3rd_day.py) (lines 34–39)

### Question

Read a total number of seconds and print hours, minutes and seconds.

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
total=int(input("Enter the total seconds :"))
hour=total//3600
remainder=total%3600
mini=remainder//60
second=remainder%60
print(hour, mini,second)
```

### Output

```text
Enter the total seconds :3725
1 2 5
```

---

## 17. Promotion Eligibility

**File:** [`3rd_day.py`](3rd_day.py) (lines 42–45)

### Question

Read experience (years), performance rating and attendance percentage. Eligible if experience ≥ 5, rating ≥ 8 and attendance ≥ 90.

### Sample Input

```text
6
9
95
```

### Sample Output

```text
elligible
```

### Code

```python
experience=int(input("Enter the experience:"))
performance=int(input("Enter the performance rating"))
att=float(input("Enter the atendance percentage:"))
print(["Not elligible", "elligible"] [experience>=5 and performance>=8 and att>=90 ])
```

### Output

```text
Enter the experience:6
Enter the performance rating9
Enter the atendance percentage:95
elligible
```

---

## 18. Sum of First and Last Digit

**File:** [`3rd_day.py`](3rd_day.py) (lines 48–52)

### Question

Read a 4-digit number, add its first and last digits, and say whether the sum is odd or even.

### Sample Input

```text
1234
```

### Sample Output

```text
5
Odd
```

### Code

```python
a=int(input("Enter 4 digit value:"))
b=str(a)
sum=int(b[0])+int(b[3])
print(sum)
print(["Odd","Even"][sum%2==0])
```

### Output

```text
Enter 4 digit value:1234
5
Odd
```

---

## 19. Free Shipping Eligibility

**File:** [`3rd_day.py`](3rd_day.py) (lines 55–57)

### Question

Read the order amount and whether the customer is premium. Shipping is free for orders of 999 or more, or for premium customers.

### Sample Input

```text
1200
NO
```

### Sample Output

```text
 elligible
```

### Code

```python
amt=int(input("Enter the amount:"))
offer=input("permium customer(YES/NO):")
print(["no Shipping"," elligible"][amt>=999 or offer=="YES"])
```

### Output

```text
Enter the amount:1200
permium customer(YES/NO):NO
 elligible
```

---

## 20. Interest Eligibility

**File:** [`3rd_day.py`](3rd_day.py) (lines 60–63)

### Question

Read the account balance, account age and defaulter status. Interest applies if the balance is at least 50000 and the account is at least 2 years old.

### Sample Input

```text
60000
3
YES
```

### Sample Output

```text
Elligible for intrest
```

### Code

```python
balance=int(input("Enter the amount:"))
age=int(input("Enter the account age:"))
type=input("You are a defaulter? (YES/NO)")
print(["Not Elligible","Elligible for intrest"][balance>=50000 and age>=2 and type=="YES"])
```

### Output

```text
Enter the amount:60000
Enter the account age:3
You are a defaulter? (YES/NO)YES
Elligible for intrest
```

> **Note:** As written, the account must answer YES to "defaulter" to be eligible; the usual rule would require NO.

---

## 21. Electricity Bill with Slabs

**File:** [`3rd_day.py`](3rd_day.py) (lines 66–67)

### Question

Read units used. Charge 2 per unit for the first 100, 3 per unit for the next 100 and 5 per unit above 200.

### Sample Input

```text
250
```

### Sample Output

```text
Final Bill Amount: 750
```

### Code

```python
units=int(input("Enter the Amount:"))
print("Final Bill Amount:",(min(units,100)*2)+(min(max(units-100,0),100)*3)+(max(units-200,0)*5))
```

### Output

```text
Enter the Amount:250
Final Bill Amount: 750
```

---

## 22. Spy Number

**File:** [`3rd_day.py`](3rd_day.py) (lines 71–80)

### Question

Read a number and check whether the sum of its digits equals the product of its digits.

### Sample Input

```text
1124
```

### Sample Output

```text
1124 is a spy numberr
```

### Code

```python
a=int(input("Enter The Number:"))
z=a
sum,product=0,1
while a>0:
    digit=a%10
    sum+=digit
    product*=digit
    a//=10
result="is a spy numberr" if sum==product else "NOPE"
print(z,result)
```

### Output

```text
Enter The Number:1124
1124 is a spy numberr
```

---

## 23. Strong Number

**File:** [`3rd_day.py`](3rd_day.py) (lines 83–96)

### Question

Read a number and check whether the sum of the factorials of its digits equals the number.

### Sample Input

```text
145
```

### Sample Output

```text
145 Strong number
```

### Code

```python
a=int(input("Enter a number:"))
z=a

sum=0
while a>0:
    digit=a%10
    fact=1
    for i in range(2,digit+1):
        fact*=i
    sum+=fact
    a//=10
result= "Strong number" if z==sum else "not a strong number"

print(z,result)
```

### Output

```text
Enter a number:145
145 Strong number
```

---

## 24. Harshad Number

**File:** [`3rd_day.py`](3rd_day.py) (lines 100–107)

### Question

Read a number and check whether it is divisible by the sum of its digits.

### Sample Input

```text
18
```

### Sample Output

```text
It is a harshad number
```

### Code

```python
a=int(input("Enter the number:"))
z=a
sum=0
while a>0:
    digit=a%10
    sum+=digit
    a//=10
print(["Not a harshad number","It is a harshad number"][z%sum==0])
```

### Output

```text
Enter the number:18
It is a harshad number
```

---

## 25. Palindrome Number

**File:** [`3rd_day.py`](3rd_day.py) (lines 111–121)

### Question

Read a number and check whether it reads the same backwards.

### Sample Input

```text
121
```

### Sample Output

```text
Yes
```

### Code

```python
a=int(input())
rev=0
z=a
while a>0:
    digit=a%10
    rev=rev*10 + digit
    a//=10
if(rev==z):
    print("Yes")
else:
    print("no")
```

### Output

```text
121
Yes
```

---

## 26. Discount on Price

**File:** [`3rd_day_problem1.py`](3rd_day_problem1.py) (lines 2–6)

### Question

Read a price and apply a 20% discount above 10000, 10% for 5001–9999 or 5% for 2001–4999. Print the final price.

### Sample Input

```text
12000
```

### Sample Output

```text
Final Price : 9600.0
```

### Code

```python
#discount
price=int(input("Enter the price :"))
final=max((price>10000)*(price*0.20),(price<10000 and price>5000)*(price*0.10),(price<5000 and price>2000)*(price*0.05),0)
discount=price-final
print("Final Price :",discount)
```

### Output

```text
Enter the price :12000
Final Price : 9600.0
```

---

## 27. Student Grade from Five Subjects

**File:** [`3rd_day_problem1.py`](3rd_day_problem1.py) (lines 9–13)

### Question

Read five subject marks on one line, calculate the average and print the grade.

### Sample Input

```text
85 80 90 88 82
```

### Sample Output

```text
RESULT : 85.0 Grade B
```

### Code

```python
#student grade
a,b,c,d,e=map(int,input("Enter 5 subject marks:").split())
avg=(a+b+c+d+e)/5
final=max((avg<100 and avg>90)*"Grade A",(avg<89 and avg>80)*"Grade B",(avg<79 and avg>70)*"Grade C",(avg<69 and avg>60)*"Grade E",(avg<50)*"Fail")
print("RESULT :",avg,final)
```

### Output

```text
Enter 5 subject marks:85 80 90 88 82
RESULT : 85.0 Grade B
```

---

## 28. ATM Withdrawal Rules

**File:** [`3rd_day_problem1.py`](3rd_day_problem1.py) (lines 16–21)

### Question

Read the balance, the withdrawal amount and whether the account is sufficient. Allow the withdrawal if the amount is a positive multiple of 100, at least 1000 remains and the account is sufficient.

### Sample Input

```text
5000
2000
YES
```

### Sample Output

```text
('Balance amount:', 3000)
```

### Code

```python
#ATM withdrawal
balance=int(input("Enter the balance amount:"))
withdraw=int(input("Enter amount want to withdraw:"))
rule=input("SUFFICIENT ACCOUNT(YES/NO) :")
final=balance-withdraw
print(["Check the criteria",('Balance amount:',final)][withdraw>0 and withdraw%100==0 and final>=1000 and rule=="YES"])
```

### Output

```text
Enter the balance amount:5000
Enter amount want to withdraw:2000
SUFFICIENT ACCOUNT(YES/NO) :YES
('Balance amount:', 3000)
```

---

[⬅ Back to all days](../README.md)
