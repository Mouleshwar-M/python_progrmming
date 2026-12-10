'''
n=int(input("Enter the number of element:"))
for i in range(0,n):
    for j in range(i):
        print(j,end="-")
    print()
'''
'''
#A printing
n=int(input())
for i in range(n):
    for j in range(n):
        if ((j == 0 or j == n-1) and i != 0) or (i == 0 and j != 0 and j != n-1) or i == n//2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''
#B printing
n=int(input())
for i in range(n):
    for j in range(n):
        if((j==0)or((i==0 or i==n//2 or i==n-1) and j<n-1)or(j==n-1 and i!=0 and i!=n-1 and i!=n//2)):  
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''
#c letter
n=int(input())
for i in range(n):
    for j in range(n):
        if(((i==0 or i==n-1)and j>0)or(j==0 and i!=0 and i!=n-1)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
    '''
'''
#d letter   
n=int(input())
for i in range(n):
    for j in range(n):
        if(((i==0 or i==n-1) and j!=n-1) or ((0<i<n-1)and j==n-1 and i!=0 and i!=n-1) or  (j==0)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''
#E letter
n=int(input())
for i in range(n):
    for j in range(n):
        if((j==0) or (i==0 or i==n//2 or i==n-1)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''
#F letter
n=int(input())
for i in range(n):
    for j in range(n):
        if((j==0) or (i==0 or i==n//2 )):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''
#G letter

n=int(input())
for i in range(n):
    for j in range(n):
        if(((i==0 or (i==n-1) and j!=n-1)and j!=0 ) or ((i!=0 and i!=n-1)and j==0)or ((n//3< j <n)and i==n//2)or(j==n-1 and (n//2<i<n-1))):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''
#H letter

n=int(input())

for i in range(n):
    for j in range(n):
        if((j==0 )or( j==n-1)or(i==n//2)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''
# I letter

n=int(input())

for i in range(n):
    for j in range(n):
        if((i==0 or i==n-1) or (j==n//2)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''
#J letter
n=int(input())
for i in range(n):
    for j in range(n):
        if((i==0)or((j==n//1.2)and 0<i<n//1.1)or((i==n-1)and n/9<j<n/1.3 )or(j==0)and n/1.5<i<n-1):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
'''
#k letter
n=int(input())
for i in range(n):
    for j in range(n):
        if((j==0)or((i+j==n)and i<n//2)or((i==j)and i>=n//2)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
'''
# L letter


n=int(input())
for i in range(n):
    for j in range(n):
        if((i==n-1 or j==0)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
