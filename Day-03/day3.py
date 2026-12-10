'''
a=int(input())
square=a*a
sum=0
while square>0:
    digit=square%10
    sum+=digit
    square//=10
    

result="YES" if sum==a else "NO"
print(result)
'''
'''
a=int(input())
b,c=0,1
for _ in range(a):
    print(b,end=" ")
    b,c=c,b+c

'''
'''
#MOVIE BOOKING
age=int(input("Enter the age:"))
price=max(((age<=12)*100 ),(age>12 and age<59)*200,(age>60)*150)
print("THE FINAL PRICE :",price)
'''
'''
#EMPLOYEE SALARY
exp=int(input("Enter the age :"))

salary=float(input("Enter the salary :"))

final=max((exp<2)*salary,(exp<=5 and exp>2)*(salary*1.05),(exp<10 and exp>6)*(salary*1.10),(exp>10)*(salary*1.15))

print("Final Salary:",final)
'''
'''
#water bill
a=int(input("Enter The Bill Amount:"))
final=min(a,50)*2+min(max(a-50,0),50)*3+ max((a-100),0)*5
print("FINAL BILL AMOUNT:",final)
'''
'''
#mobile recharge

data=int(input("Enter your recharge paln :"))
final=max((data<199)*0,(data>199 and data<399)*1,(data<599 and data>400)*3,(data>600)*5)

print("ADDITIONAL",final,"GB")
'''
'''
#licence problem

age=int(input("Enter the age of vehicle :"))
acc=input("Enter wether your vehicle face any accident(YES/NO):")
id=int(input("Enter the licence issued year :"))
current_year=2026-id
final=(age<5 and acc=="YES" and current_year<=10)
print(["NOT SPECIAL DISCOUNT","SPECIAL DISCOUNT"][final])

'''
'''
#parking charge
time=int(input("Enter The Duration OF Parking(hour):"))
final=min(time,2)*30+min(max(time-2,0),3)*20 + max(time-5,0)*15
print("FINAL AMMOUNT:",final,"for",time,"DURSTION")
'''
'''
#average
s1=int(input("Enter Subject 1:"))
s2=int(input("Enter Subject 2:"))
s3=int(input("Enter Subject 3:"))
avg=(s1+s2+s3)/3
print(["FAIL",(avg,"PASS")][s1>40 and s2>40 and s3>40 and avg>=50])
'''
'''
#electricity powe usage
unit=int(input("Enter the units:"))
final=max((unit<100)*"NORMAL USAGE",(unit>100 and unit<300)*"MODERATE USAGE",(unit>301 and unit<500)*"high usage",(unit>500)*"CRITICAL USAGE")
print(final)
'''
#library usage
age=int(input("Enter Your Age:"))
id=int(input("Enter your id :"))
fee=input("Did you have any Fine amount(YES/NO)? :")

print(["Not Elligible","Elligible"][age>18 and id==121212 and fee=="NO"])

