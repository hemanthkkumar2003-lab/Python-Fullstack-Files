Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#String Methods
#Length
a='python'
len(a)
6

b='python course'
len(b)
13

#Count
a='Twinkle Twinkle Little Star'
a.count('Twinkle')
2
a.count('l')
3
a.count('')
28
a.count("")
28
a.count(' ')
3

 
#find
a='python'
a.find(t)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    a.find(t)
NameError: name 't' is not defined
>>> a.find('t')
2
>>> 
>>> 
>>> a.find("o")
4
>>> a='hello'
>>> a.find('l')
2
>>> a.find('z')
-1
>>> 
>>> #Escape Sequence
>>> #\n for new tab
>>> #\t for tab space
>>> 
>>> c='name:\nphone.no:\tmail.id:\naddr:'
>>> print(c)
name:
phone.no:	mail.id:
addr:
>>> 
>>> 
>>> #Replace
...     
>>> a='wait until you succeed'
>>> a.replace('wait','work')
'work until you succeed'
>>> a
'wait until you succeed'
>>> b=a.replace('wait','word')
>>> b
'word until you succeed'
>>> 'word until you succeed'
'word until you succeed'
>>> 
>>> 
>>> #Uppercase
>>> d='codegnan'
>>> d.upper()
'CODEGNAN'
>>> 
>>> #captalize
>>> e='codegnan'
>>> e.capitalize()
'Codegnan'

#Lower
f='FRESHER'
f.lower()
'fresher'

#Title
g='first day'
g.title()
'First Day'


#isupper
#islower
#isalpha
#isdigit
#isalnum
a='picture'
a.isupper
<built-in method isupper of str object at 0x000001EB827AE3A0>
a.isupper()
False
a.islower()
True
a.isalpha()
True
a.isdigit
<built-in method isdigit of str object at 0x000001EB827AE3A0>
a.isdigit()
False
a.isalnum()
True

a='1233'
a.isupper()
False
a.islower()
False
a.isalpha()
False
a.isdigit
<built-in method isdigit of str object at 0x000001EB827AE4F0>
a.isdigit()
True
a.isalnum()
True

a='123 aaabb'
a.isupper()
False
a.islower()
True
a.isalpha()
False
a.isdigit()
False
a.isalnum()
False

b='abc@gmail.com'
b.isupper()
False
b.islower()
True
b.isalpha()
False
b.isdigit()
False
b.isalnum()
False


c='java course'
c.startwith('j')
Traceback (most recent call last):
  File "<pyshell#99>", line 1, in <module>
    c.startwith('j')
AttributeError: 'str' object has no attribute 'startwith'. Did you mean: 'startswith'?
c.startswith('j')
True
c.endswith('e')
True
c.startswith('e')
False
c.endswith('j')
False
False
False


#Strip
#lstrip and rstrip
a='          Hemanth         '
a.strip(0
        a.strip()
        
SyntaxError: '(' was never closed
a.strip()
        
'Hemanth'
a.lstrip()
        
'Hemanth         '
a.rstrip()
        
'          Hemanth'

#Split
        

a='im learning python fullstack course'
        
a.split()
        
['im', 'learning', 'python', 'fullstack', 'course']
b=a.split()
        
b
        
['im', 'learning', 'python', 'fullstack', 'course']
b[0]
        
'im'

#Join
        

a='rjy','eluru','kmt'
        
''.join(a)
        
'rjyelurukmt'
' '.join(a)
        
'rjy eluru kmt'
'_'.join(a)
        
'rjy_eluru_kmt'
a='rjy'
        
'1'.join(a)
        
'r1j1y'
a='rjy city'
        
'00'.join()
        
Traceback (most recent call last):
  File "<pyshell#135>", line 1, in <module>
    '00'.join()
TypeError: str.join() takes exactly one argument (0 given)
'00'.join(a)
        
'r00j00y00 00c00i00t00y'
a='data','centre'
        
'_'.join(a)
        
'data_centre'
