
int z[12]
for i in range(len(z))
j=1
i=0
temp=0

for i in range(0,len(z)-1,2):
  
   print(j)
   temp=z[i]
   z[i]=z[i+1]
   z[i+1]=temp

       
   print(z)
