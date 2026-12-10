'''a = [10, 20, 10, 30, 20, 40, 50, 30]
result=[]
for i in a:
    if i not in result:
        result.append(i)
print(result)
'''
'''
a = [45, 90, 67, 90, 34, 78, 67]
first=0
second=0
for i in a:
    if i>first:
        second=first
        first=i
    elif i>second and i!=first:
        second=i
        
print("First largest:",first)
print("Second largest:",second)
'''
'''
a = [-10, 20, 0, -5, 30, -15, 0, 8]
positive=[]
negative=[]
zero=[]
for i in a:
    if i>0:
        positive.append(i)
    elif i<0:
        negative.append(i)
    elif i==0:
        zero.append(i) 
print("Positive list:",positive)
print("Negative list:",negative)
print("Zeros :",zero)
'''

'''
a = [10, 20, 30, 40, 50, 60]
#result=a[-2:]+a[:-2]
for i in range(2):
    x=a.pop()
    a.insert(0,x)
print(a)
#print(result)
 '''
'''
a = [10, 20, 30, 40, 20]
b = [30, 40, 50, 60, 30]
for i in a:
    if i in b:
        print(i)
'''
'''
a = [12, 15, 18, 21, 24, 27, 30, 33]
e_c=0
o_c=0
for i in a:
    if i%2==0:
        e_c+=1
    else:
        o_c+=1
print("EVEN Count:",e_c)
print("ODD Count:",o_c)
'''
'''
employee = ("Arun", 101, 30000)
a=()
name,rol,salary=employee
final=salary+((salary*10)/100)
a=(name,rol,final)
print(a)
'''
'''
a = [1, 3, 5, 7]
b = [2, 4, 6, 8]
result=[]
for i in range(len(a)):
    result.append(a[i])
    result.append(b[i])
print(result)
'''
'''
marks = [
    [70, 80, 90],
    [85, 75, 80],
    [90, 95, 85]
]
high=0
row=0

for i in range(len(marks)):
    total=0
    for j in range(len(marks)):
        total+=marks[i][j]
        if total>high:
            high=total
            row=i+1
print("Row :",row)
print("Total :",high)
'''
'''
a = [5, 10, 5, 20, 5, 30, 10]
target = 5
result=[]
for i in a:
    if i!=target:
        result.append(i)
print(result)
'''
#section B
'''
data = [4, 2, 4, 3, 2, 4, 5, 3, 2]
result=[]
for i in data:
    if i not in result:
        count=0
        for j in data:
            if i==j:
                count+=1
        print(i,"->",count)
        result.append(i)
'''


'''
a = [1, 2, 4, 6, 7, 10]
result=[]
for i in range(1,11):
    if i not in a:
        result.append(i)
print(result)
'''

'''
a = [16, 17, 4, 3, 5, 2]
result=[]
for i in range(len(a)):
    flag=True
    for j in range(i+1,len(a)):
        if a[i]<a[j]:
            flag=False
            break
    if flag:
            result.append(a[i])
print(result)
'''

'''
a = [0, 5, 0, 3, 8, 0, 2, 9]
result=[]
zero=[]
for i in a:
    if i!=0:
        result.append(i)
    else :
        zero.append(i)
print(result+zero)
'''

'''
a = [1, 2, 3, 1, 2, 3, 4, 0, 5]
current=[a[0]]
long=[a[0]]


for i in range(1,len(a)):
    if a[i]>a[i-1]:
        current.append(a[i])
    else:
        if len(current)> len(long):
            long=current[:]
        current=[a[i]]
if len(current)> len(long):
    long=current[:]
print(long)
'''

'''
a = [2, 7, 11, 15, 3, 6]
target = 9
result=[[],[]]
for i in range(len(a)):
    for j in range(i+1,len(a)):
        if a[i]+a[j]==target:
            print((a[i],a[j]))
'''

#90 degree matrix turn
'''
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
result=[]
for i in range(len(matrix)):
    row=[]
    for j in range(len(matrix)-1,-1,-1):
        row.append(matrix[j][i])
    result.append(row)
for z in result:
    print(z)

'''

#diagonal matrix addition
'''
matrix = [
    [5, 3, 8],
    [1, 7, 4],
    [9, 2, 6]
]
primary=0
secondary=0
for i in range(len(matrix)):
    primary+=matrix[i][i]
    secondary+=matrix[i][len(matrix)-1-i]
    difference=primary-secondary
if difference<0:
    difference=-difference
print("Primary", primary)
print("Secondary",secondary)
print("Difference",difference)
'''
matrix = [
    [1, 2, 3],
    [4, 5, 6]
    
]
result=[]
for i in range(len(matrix)):
    row=[]
    for j in range(len(matrix)):
        row.append(matrix[j][i])
    result.append(row)
for z in result:
    print(z)
