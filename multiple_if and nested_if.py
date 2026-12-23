#Multiple_if

'''a=5
b=12
if a>b:
    print('A is greater')
if b>a:
    print('B is greater')
if a!=b:
    print('A and B are not equal')'''


'''a=5
b=12
if a<b:
    print('A is greater')
if b>a:
    print('B is greater')
if a!=b:
    print('A and B are not equal')'''

'''a=[12,13,14,15]
b=14
if b in a:
    print('B: ',b)
if b not in a:
    print('Not There')'''

'''a=65
b=90
if a<b and b>a:
    print('1')
if b>a or a<b:
    print('2')
if not b<a:
    print('3')'''

'''a=[12,13,14,15,16]
b=(14,15)
if type(a) is list:
    print('2')
if type(b) is not list:
    print('5')'''


#Exapmle-programs
'''age=int(input('enter age: '))
marks=int(input('enter marks: '))
attendance=int(input('enter attendance: '))
if age>18:
    print('eligible for scholarshhip')
if marks>70:
    print('allows to college')
if attendance>80:
    print('allows to write exams')'''


#Nested-if
'''a=5
b=12
if a<b:
    print('A is greater')
    if b>a:
        print('B is greater')
        if a!=b:
            print('A and B are not equal')'''


'''a=int(input())
b=int(input())
if a>b:
    print('A is greater')
    if b>a:
        print('B is greater')
    else:
        print('inside else')
        if a!=b:
            print('A and B are not equal')
        else:
            print('inside inside else')
else:
    print('main else')'''


#Task Programs
#Social-media-login
'''un=str(input())
pas=int(input())
if un =='pooja':
    if pas==1234:
        print('login succesful')
    else:
        print('wrong password')
else:
    print('Invalid Credentials')'''



''''un=str(input())
pas=int(input())
if un =='pooja'and pas==1234:
        print('login succesful')
else:
    print('Invalid Credentials')'''
