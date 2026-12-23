#LIST COMPREHENSION -  Every list comprehension can be re-return as a for loop,
#                      but every for loop can't be re-return in list comprehension.

a=['codegnan','python','course']
#['CODEGNAN','PYTHON','COURSE']
#print(a.upper())

'''b=str(a)
print(b.upper())'''


'''b=[]
for i in a:
    b.append(i.upper())
print(b)'''


'''for i in a:
    print(i.upper(),end=' ')'''

#list commprehension
#syntax
#a=[expr for var in collection/range]
'''b=[i.upper() for i in a]
print(b)'''




#TASKS
'''a=['apple','banana','grapes']
#['Apple', 'Banana', 'Grapes']
d=[i.title() for i in a]
print(d)'''


'''a=[1,2,4,5,6,8,12,13]
#[1,4,16,25,36,64,144,169]
#method- 1
b=[(i*i) for i in a]
print(b)
#method- 2
b=[i**2 for i in a]
print(b)
#method- 3
b=[pow(i,2) for i in a]
print(b)'''

'''a=int(input())
for i in range(a):
    print(i,end=' ')'''


'''b=[i for i in range(16)]
print(b)'''

'''b=[i for i in range(0,16,2)]
print(b)'''

'''b=[i for i in range(16) if i%2==0]
print(b)'''

'''b=[i for i in range(16) if i%2!=0]
print(b)'''

'''b=[i*i for i in range(16) if i%2==0]
print(b)'''


'''a=['banana','mango','grapes','kiwi','dragon','berry']
b=[i for i in a  if 'a' in i]
print(b)

b=[i for i in a  if 'a' not in i]
print(b)'''


#no elif usage in list comprehension
#if-else usage in list comprehension
'''a=int(input())
b=[i*i if i%2==0 else i*5  for i in range(a)]
print(b)'''


'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
#[6,6,6,6,6]
c=[a[i]+b[i] for i in range(len(a)) ]
#or
c=[a[i]+b[i] for i in range(5)]
print(c)'''
