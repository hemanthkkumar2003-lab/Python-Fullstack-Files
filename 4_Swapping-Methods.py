Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Swapping Methods
#method-1
a=1
b=2
a,b=b,a
a
2
b
1


#Method-2
a=1
b=2
Temp=0
Temp=a
a=b
b=Temp
a
2
>>> b
1
>>> 
>>> 
>>> #Method-3
>>> a=1
>>> b=2
>>> a=a+b#1+2=3
>>> b=a-b#3-2=1
>>> a=a-b#3-1=2
>>> a
2
>>> b
1
>>> 
>>> 
>>> #Method-4
>>> a=1
>>> b=2
>>> a=a+b
>>> b=a-b
>>> a=a-b
>>> print('after swapping a=%.2f, b=%.2f'%(a,b))
after swapping a=2.00, b=1.00
>>> 
