'''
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
'''
'''
maths=int(input("Maths mark:"))
science=int(input("Science mark:"))
avg=(maths+science)/2
result="Scholarship is granted" if (maths>=80 and science>=80 and avg>=85) else "Not elligible"
print(result)
'''
'''
password="Mouly"
username="MOULESHWAR"
pass1, username1=map(str, input("Enter the password and username:").split())
result= "Login successfully" if password==pass1 and username==username1 else "VERIFY USERNAME AND PASSWORD"
print(result)
'''
'''
amount=float(input("Enter the final bill amount:"))
discount=max(20*(amount>10000),10*(amount>5000),5*(amount>2000))
final=amount-((amount-discount)/100)
print(final)
'''
'''
total=int(input("Enter the total seconds :"))
hour=total//3600
remainder=total%3600
mini=remainder//60
second=remainder%60
print(hour, mini,second)
'''
'''
experience=int(input("Enter the experience:"))
performance=int(input("Enter the performance rating"))
att=float(input("Enter the atendance percentage:"))
print(["Not elligible", "elligible"] [experience>=5 and performance>=8 and att>=90 ])
'''
'''
a=int(input("Enter 4 digit value:"))
b=str(a)
sum=int(b[0])+int(b[3])
print(sum)
print(["Odd","Even"][sum%2==0])
'''
'''
amt=int(input("Enter the amount:"))
offer=input("permium customer(YES/NO):")
print(["no Shipping"," elligible"][amt>=999 or offer=="YES"])
'''
'''
balance=int(input("Enter the amount:"))
age=int(input("Enter the account age:"))
type=input("You are a defaulter? (YES/NO)")
print(["Not Elligible","Elligible for intrest"][balance>=50000 and age>=2 and type=="YES"])
'''
'''
units=int(input("Enter the Amount:"))
print("Final Bill Amount:",(min(units,100)*2)+(min(max(units-100,0),100)*3)+(max(units-200,0)*5))
'''

'''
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
'''
'''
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

'''
'''
a=int(input("Enter the number:"))
z=a
sum=0
while a>0:
    digit=a%10
    sum+=digit
    a//=10
print(["Not a harshad number","It is a harshad number"][z%sum==0])
'''

'''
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
'''



