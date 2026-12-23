#Conditions
# if,elif and else
# We can perform in many ways like
# if, if-elif, if-else, if-elif-else, multiple-if, multiple-elif, nested-if.
#Using Comparision operators <,>,<=,>=,==,!=

# condition - If
#<
'''a=4
b=5
if a<b:
    print('It was less')'''

#>
'''a=4
b=5
if a>b:
    print('It was more')'''
#it shows blank because we didnt right whappen if it was false,we dont get any errror.

#<=
'''a=4
b=5
if a<=b:
    print('It was less')'''

#>=
'''a=4
b=5
if a>=b:
    print('It was more')'''

#==
'''a=4
b=5
if a==b:
    print('It was equal')'''

#!=
'''a=4
b=5
if a!=b:
    print('It was true')'''

'''a=40
if a<100:
    print('It was less')'''



#we can use this for strings as well.
'''a='DSA'
b='C++'
if a!=b:
    print('Not Match')'''



#Logical Operators (and,or,not)
# and 
'''a=4
b=5
if a<b and b>a:
    print('yes')'''

'''a=4
b=5
if a>b and b<a:
    print('no')'''

# or 
'''a=4
b=5
if a<b or a>b:

    print('yes')'''

# not
'''a=4
b=5
if not a<b and b>a:
    print('True')'''


'''a=4
b=5
if not a>=b and a<=b:
    print('True')'''


#run Time
'''a=input()
b=input()
if a<=b and a!=20 or a>10:
    print('Aindhi')'''



#Identify Operators  (is, is not)
# is 
'''a=10
b=20
if type(a) is int:
    print('True')'''


#is not
'''a=10
b=20
if type(a) is not int:
    print('False')'''

#run time
'''a=eval(input())
if type(a) is int:
    print('It was a number')'''




#Membership Operator (in, not in)
# in 
'''a=[1,2,3,4,5]
if 4 in a:
    print('It has')'''

# not in
'''a=[1,2,3,4,5]
if 7 not in a:
    print('It hasnt')'''


#run time
'''a=input()
b=input()
if b in a:
    print('Available')'''

a=eval(input())
if a>=100:
    print('Greater than 100')
