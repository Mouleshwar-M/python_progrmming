'''
#discount
price=int(input("Enter the price :"))
final=max((price>10000)*(price*0.20),(price<10000 and price>5000)*(price*0.10),(price<5000 and price>2000)*(price*0.05),0)
discount=price-final
print("Final Price :",discount)
'''
'''
#student grade
a,b,c,d,e=map(int,input("Enter 5 subject marks:").split())
avg=(a+b+c+d+e)/5
final=max((avg<100 and avg>90)*"Grade A",(avg<89 and avg>80)*"Grade B",(avg<79 and avg>70)*"Grade C",(avg<69 and avg>60)*"Grade E",(avg<50)*"Fail")
print("RESULT :",avg,final)
'''
'''
#ATM withdrawal
balance=int(input("Enter the balance amount:"))
withdraw=int(input("Enter amount want to withdraw:"))
rule=input("SUFFICIENT ACCOUNT(YES/NO) :")
final=balance-withdraw
print(["Check the criteria",('Balance amount:',final)][withdraw>0 and withdraw%100==0 and final>=1000 and rule=="YES"])
'''
