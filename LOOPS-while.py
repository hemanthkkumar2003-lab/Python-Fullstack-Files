
#LOOPS
#while
'''a=int(input())
while True:
    if a>=18:
        print('Eligible for vote')
        break
    else:
        print('Not eligible')
        break'''


#Range- the range function returns a sequence of numbers,
#       starting from 0 by default and increamnets by 1 by 1 and stops before a specified
#       number.
#range()
#start-stop-step
'''for i in range(10):
    print(i)'''
    
'''for i in range(10,25):
    print(i)'''

'''m=int(input())
if m in range(91,102):
    print('Grade A')
elif m in range(81,92):
    print('Grade B')
elif m in range(71,82):
    print('Grade C')
elif m in range(50,72):
    print('Grade D')
else:
    print('Fail')'''




#Difference B/W break,continue and pass

#Break - the break statement is used to terminate the entire loop.
#Continue - the continues statement is used to skips the currrent itteration
#and rest of the code will continue.
#Pass - A pass is a null statement, it does nothing but syntactically we need.


#Break
'''a=15
while a>1:
    print(a)
    a-=1
    if a==7:
        break'''

'''a=15
while a>1:
    a-=1
    if a==7:
        break
    print(a)'''

'''a=15
while a>1:
    a-=1
    if a==7:
        break
print(a)'''

'''for i in range(20):
    if i ==10:
        break
    print(i)'''

'''a='python'
for i in a:
    print(i)'''

'''a='python'
for i in a:
    if i=='t':
        break
    print(i)'''




#Continue
'''a=10
while a>1:
    print(a)
    a-=1
    if a==5:
        continue'''

'''a=10
while a>1:
    a-=1
    if a==5:
        continue
    print(a)'''

'''for i in range(20):
    if i==11:
        continue
    print(i)'''

'''a='python'
for i in a:
    if i=='h':
        continue
    print(i)'''




#Pass
'''a=10
while a>1:
    print(a)
    a-=1
    if a==6:
        pass'''

'''for i in range(8):
    if i==5:
        pass
print(i)'''







#TASK
#ATTENDENCE TRACKER
'''p=0
a=0
while True:
    t=int(input('No.Of Students: '))
    for i in range(t):
        inp=input('Give Present(p) OR Absent(a): ')
        if inp == 'p':
            p+=1
        else:
            a+=1
    print('Total : ',t)
    print('Present: ',p)
    print('Absent: ',a)
    break'''

'''m=int(input())
if m in range(91,102):
    print('Grade A')
elif m in range(81,92):
    print('Grade B')
elif m in range(71,82):
    print('Grade C')
elif m in range(50,72):
    print('Grade D')
else:
    print('Fail')'''




 
