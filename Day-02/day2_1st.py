'''a=float(input("Enter the price:"))
b=int(input("Enter the quantity:"))
c=int(input("Enter  the discount :"))

total=(b*a*c)/100
final=(a*b)-total
print(final)

a=int(input("Enter the total second:"))
hour=a//3600
remainder=a%3600
mini=remainder//60
#remainder=mini%60
sec=remainder%60

print(hour,mini,sec)



a=int(input("Enetr the mark: "))

if a>90:
    print("Pass")
elif a>40:
    print("Distincrion")
else:
    print("Fail")



    
mark = int(input())
sport_input=input("DID YOU HAVE MEDEL(YES/NO): ")
sport_medal=sport_input.lower()="YES"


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
'''
'''a=int(input("Enter the 1st number"))
b=int(input("Enter the 2nd number:"))

print(bin(a&b))
print(bin(a|b))
print(bin(~b))
print(bin(a>>b))
print(bin(a<<b))
print(bin(a^b))
'''
'''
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
'''
'''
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

'''
'''
a=int(input("Enter the number:"))
sum=0
for i in range(1,a):
    if a%i==0:
        sum+=i
if sum==a:
    print(a,"It is a perfect number")
else:
    print("Not a perfect number")

'''
'''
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

'''
'''
a=int(input())
u=int(input("Upper"))
c=int(input("lower"))
print(["False","True"][a<u and a>c])
'''
'''
a=int(input("Enter the 1st number :"))
b=int(input("Enter the 2nd number :"))
print("ANDin binary",bin(a&b))
print("OR in binary",bin(a|b))
print("XOR in binary",bin(a^b))
print("AND in integer",int(a&b))
print("OR in integer",int(a|b))
print("XOR in integer",int(a^b))

'''
'''
a=int(input("Enter the 1st number:"))
b=int(input("Enter the 2nd number:"))
print("Addition",(a+b))
print("Subtraction:",(a-b))
print("Multiplication:",(a*b))
print("Division:",(a/b))
print("Floor division:",(a//b))
print("Modulus:",(a%b))
print("Exponentioal:",(a**b))
'''
'''
a=int(input())
b=int(input())
a=a^b
b=a^b
a=a^b
print(a,b)
'''
'''
a=[1,2,3,4]
b=[1,2,3,4]
print(a is b)
print(a is not b)
print(a == b)

'''
a=int(input("1st number:"))
b=int(input("2nd number:"))
x,y=a,b
while y!=0:
    x,y=y,x%y
print(x==1)
