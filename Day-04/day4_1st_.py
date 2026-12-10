'''
#electricity bill

unit=int(input("Enter the bill amount:"))
final=min(unit,100)*2+min(max(unit-100,0),100)*3+min(max(unit-200,0),100)*5+max(unit-300,0)*7
print("FINAL BILL AMOUNT:",final)       
'''

#tables
'''
num=int(input("Enter the number :"))
for i in range(1,10):
    print(num,"X",i,"=",(num*i))
'''
'''
#factor identification
num=int(input("Enter the number:"))
for i in range(1,num+1):
   print((num%i==0)*i c)

'''
'''
#factorial
a=int(input("Enter the value :"))
fact=1
for i in range(2,a):
    fact*=i
print("Factorial value of",a,"is:",fact)
'''
'''
#reverse a number
num=int(input("Enter the number:"))
rev=0
numm=str(num)
for i in range(1,len(numm)+1):
    digit=num%10
    rev=rev*10+digit
    num//=10
print(rev)
'''
'''
#counting digit ofnumber
num=int(input("Enter the number:"))
count=0
for i in range(0,len(str(num))):
    count+=1
    num//=10
print(count)
'''
'''
#palindrome
num=int(input("Enter the number:"))
z=num
rev=0
for i in range(0,len(str(num))):
    digit=num%10
    rev=rev*10+digit
    num//=10
print(["Not a Palindrome","Palindrome"][z==rev])
'''

'''
#star patern printing(right angle triangle)
a=int(input("Enter the number :"))
for i in range(1,a+1):
    for j in range(1,i+1):
        print(j,end="")
    print()
'''


'''
#star patern printing(right angle triangle)
    
a=int(input("Enter the number :"))
for i in range(a,0,-1):
    for j in range(i):
        print(j,end="")
    print()
'''
'''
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
'''   
print()


