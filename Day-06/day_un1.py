'''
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
'''
'''
#to print non repeating charecter
a=input().strip()
for i in range(len(a)):
    c=0
    for j in range(len(a)):
        if a[i]==a[j]:
            c+=1
    if c==1:

        print(a[i])
'''
'''
#to print string without reeating value
s=input().strip()
b=""
for i in s:
    if i not in b:
        b+=i
print(b)
  '''

'''
#toogle charecter with function
s=input().strip()
for i in s:
    if i.isupper():
        print(i.lower())
    elif i.islower():
        print(i.upper())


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
'''
'''
#print first letter as uppe case
s=input()
b=s.split()
print(b)
result=''
for i in b:
    result+=(i[0].upper() + ".")
print(result[::-1])
'''
'''
#print reverse word in a sentence
s=input()
b=s.split()
rev=""
for i in b:
    print( i[::-1], end=" ")
'''
'''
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

'''
'''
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
'''
'''
a=int(input())
for i in range (a):
    for j in range (a):
        if((j==0) or ((i+j==a-1)and i<=a//2) or ((i==j)and i>=a//2)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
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
