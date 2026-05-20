
#groupl=["ajjhhh","b","c","d"]
#print(groupl[0][1],groupl[1],groupl[2])
#groupT={"name":"meenakshi", "age":24, "hobbies":'read,write'}
#groupT[1]=20
#print(groupT)
#groupS={"a",20,15,11,15}
#print(groupS)
# list
groupL=["alice","diana","evelyn"]
groupL[1]="charles"
print(groupL)
print(groupL[1][-1])
#tupple
groupT=("alice","diana","evelyn")
print(groupT)
print(groupT[1][-1])
#dictionary
groupD={"no_1":"alice","no_2":"diana","no_3":"evelyn"}
groupD[1]="charles"
print(groupD)
print(groupD["no_1"][-1])
#set
groupS={1,2,3,4,5,56,7,76,6,4,3,3}
print(groupS)
#print(groupS[1][-1])
#type
print(type(groupL))
print(type(groupT))
print(type(groupD))
print(type(groupS))
#typecast
age=input("enter your age")
print(age)
age=int(input("enter your age"))
print(type(age))
height=float(input("enter height"))
print(type(height))
height=162.5
print(type(height))
groupL=["alice","diana","evelyn"]
groupL=set["alice","diana","evelyn"]
print(groupL)
print(type(groupL))