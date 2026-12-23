Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Concatenation
f_name='Hemanth'
l_name='Kumar'
print(f_name+l_name)
HemanthKumar
print(f_name+' '+l_name)
Hemanth Kumar
print(f_name.title()+l_name.title())
HemanthKumar
print((f_name+' '+l_name).title())
Hemanth Kumar


#Formatting
a=33
b=22
print(a+b)
55
print('total of a+b= ',a+b)
total of a+b=  55
print('total of a+b=',a+b)
total of a+b= 55
city='Rajahmundry'
print("I'm from the city",city )
I'm from the city Rajahmundry


#Format
char1='motu'
char2='bheem'
print("Hello {} {}")
Hello {} {}
print("Hello {}{}".format(a,b))
Hello 3322
>>> print("Hello {}{}".format(char1,char2))
Hello motubheem
>>> print("Hello {} {}".format(char1,char2))
Hello motu bheem
>>> print("Hello {} Hello {}".format(char1,char2))
Hello motu Hello bheem
>>> print("Hello {}\nHello {}".format(char1,char2))
Hello motu
Hello bheem
>>> print(("Hello {}\nHello {}".format(char1,char2)).title())
Hello Motu
Hello Bheem
>>> 
>>> 
>>> #Formating String (fstring)
>>> a='Chatrapathi'
>>> b='bhikshu yadav'
>>> print(f' hello {a} {b}')
 hello Chatrapathi bhikshu yadav
>>> print(f'hello {a} and {b}')
hello Chatrapathi and bhikshu yadav
>>> print((f'hello {a} and {b}').title())
Hello Chatrapathi And Bhikshu Yadav
>>> print((f'hello {a} and {b}').upper())
HELLO CHATRAPATHI AND BHIKSHU YADAV
>>>


