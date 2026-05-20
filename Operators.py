a=3.141518571
b=2
sum=a+b
print(sum)
diff=a-b
print(diff)
pdt=a*b
print(pdt)
div=a/b
print(div)
floordiv=a//b
print(floordiv)
expo=a**b 
print(expo)
#assignment
x=3
x+=5
print(x)
x-=7
print(x)
#comparison
print(x==a)
print(x==a,x>=a)
print(x<=a)
#logical
print(x==a and x<=a)
print(x==a or x>=a)
#membership
group1=['a','s','f','g','h','j']
group1=group1+['meenakshi']
print(group1)
print('s'in group1)
print('b'in group1)
print('b' not in group1)
group2={'no_1':'a','no_2':'b'}
group2['no_4']=4
print(group2)
#
hourly_rate=50
#max_fee=300
hours_parked=float(input("enter the number of hours parked"))
is_member=True
fee=hourly_rate*hours_parked
if is_member and hours_parked>2 :
 print("members have 20% discount")
 final_fee= fee*0.8
else final_fee=fee