'''
#row wise and column wise addition
a=[[10,20,30],[10,30,60],[20,40,90]]
total=[]
for i in range(len(a[0])):
    s=0
    for j in range(len(a)):
        s+=a[j][i]   #change i with j for row wise addition
    total.append(s)
print(total)


'''
'''
#first and second and third largest element
a=[1,3,5,6,7,8]
large=0
second=0
third=0
for i in a:
    if i>large:
        third=second
        second=large
        large=i
    elif i>second :
        third=second
        second=i
    elif i>thirid:
        third=i
print("First largest number:",large)
print("Second largest number",second)
print("Third largest number:",third)
'''
#remove duplication
a=[12,23,23,14,14,56]
rev=[]
'''
for i in a:
    if i not in rev:
        count=0
        for j in a:
            if i==j:
                count+=1
        if count>1:
            print(i,"repeats",count,"Times")
        rev.append(i)'''
for i in a:
    if i not in rev:
        rev.append(i)

print(rev)
