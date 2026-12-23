#Run_Time_Input

'''a=input()
b=input()
print(a+b)'''



#Integer
'''a=int(input())
b=int(input())
print(a+b)'''
#we can't give flaot values.



#float
'''a=float(input())
b=float(input())
print(a+b)'''
#we can use integer values too.



#String
'''a=str(input('Enter data of first string= '))
b=str(input('Enter data of second string= '))
print(a+b)'''
#it is not mandatory to place str before input(),
#because python is string based'.

'''a=input('Enter data of first string= ')
b=input('Enter data of first string= ')
print(a+' '+b)'''



#Complex
'''a=complex(input('Enter data of first complex= '))
b=complex(input('Enter data of first complex= '))
print(a+b)'''


#Boolean
'''a=bool(input('Enter data of first string= '))
b=bool(input('Enter data of first string= '))
print(a+b)'''
#here the output will be 2(n.f_inp)because we have two arguments
#Either True or False,
#its not data type conv to get 1 and 0 as 1(True)+0(False)=0.
#we can give numbers also but it will take as aruguments.



'''a=int(input())
b=int(input())
option=input(Choose Option
1. Add
2. Sub
3. Mul
)
opt=option
if (opt==1):
    print(a+b)
elif (opt==2):
    print(a-b)
else:
    print(a*b)'''


#evaluate
'''a=eval(input())
b=eval(input())
print(a+b)'''
