Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#OPERATORS

#Arthematic

a=15
b=8
print(a+b)
23
print(a-b)
7
print(a*b)
120
print(a//b)
1
print(a/b)
1.875
print(a%b)
7


#Assignment
a=11
b=5
print(a+=b)
SyntaxError: invalid syntax
a+=b
a
16
b+=a
b
21
b-=a
b
5
b*=a
b
80
b//=a
b
5
b/=a
b
0.3125
b**=a
b
8.271806125530277e-09
b%=a
b
8.271806125530277e-09


#Comparision
a=5
b=4
a>b
True
b>a
False
b<a
True
b>=a
False
b<=a
True
b==a
False
b!=a
True


#Logical

a=7
b=3
a<b and b>a
False
a>b and b<a
True
a>=b and b<=a
True
a<=b and b>=a
False
a!=b and b!=a
True
a!=b and b==a
False
>>> a<b or b>a
False
>>> a>b or b<a
True
>>> a<b not b>a
SyntaxError: invalid syntax
>>> not True
False
>>> not False
True
>>> 
>>> 
>>> #Identify
>>> a=7
>>> type (a) is int
True
>>> type (a) is not int
False
>>> type (a) is not float
True
>>> type (a) is float
False
>>> type (a) is str
False
>>> type(a) is not str
True
>>> type (a) is complex
False
>>> type (a) is not complex
True
>>> type (a) is bool
False
>>> type (a) is not bool
True
>>> 
>>> 
>>> #Membership
>>> a=12,35,55,74,33
>>> 11 in a
False
>>> 12 in a
True
>>> 51 not in a
True
>>> 55 not in a
False
>>> 
>>> 
>>> #Bitwise
