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
