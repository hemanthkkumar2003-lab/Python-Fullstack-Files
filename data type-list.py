Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list
a=[1,22.2,'bro',43+34j,True,False]
print(a)
[1, 22.2, 'bro', (43+34j), True, False]
type (a)
<class 'list'>
a=[11,12,14]
a.append(15)
a
[11, 12, 14, 15]
a.append([16,17])
a
[11, 12, 14, 15, [16, 17]]
<class 'list'>
SyntaxError: invalid syntax
#append

#Extend
a=['a','b','c']
a.extend('d')
a
['a', 'b', 'c', 'd']
a.extend(['e','f','g'])
a
['a', 'b', 'c', 'd', 'e', 'f', 'g']


#insert
a=[1,2,3,4,6]
a.insert(4,5)
a
[1, 2, 3, 4, 5, 6]
a=['a','b','c','e']
a.insert(3,'d')
a
['a', 'b', 'c', 'd', 'e']



#index

a=['vjy','rjy','hyd','vzg']
a.index('hyd')
2
a.index(['hyd','vzg'])
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    a.index(['hyd','vzg'])
ValueError: list.index(x): x not in list
a.index('rjy')
1


#sort
a=[0,6,2,7,2,4,9]
a.sort()
a
[0, 2, 2, 4, 6, 7, 9]
a=['finger','rat','unicorn','block']
a.sort()
a
['block', 'finger', 'rat', 'unicorn']

#reverse
a=['ind','afg','brazil','usa']
a.reverse()
a
['usa', 'brazil', 'afg', 'ind']
a=[7,4,2,9,3,1,0]
a.reverse()
a
[0, 1, 3, 9, 2, 4, 7]


#pop

a=['prabhas','rana','kattappa','anushka','amarendra bb']
a.pop()
'amarendra bb'
a
['prabhas', 'rana', 'kattappa', 'anushka']
a.pop(2)
'kattappa'
a
['prabhas', 'rana', 'anushka']


#remove
a=['grok','gemini','chatgpt','meta','claude']
a.remove('chatgpt')
a
['grok', 'gemini', 'meta', 'claude']
a.remove('claude')
a
['grok', 'gemini', 'meta']
b=a
b
['grok', 'gemini', 'meta']



#copy
a=['finger','rat','unicorn','block']
a.copy(1,2)
Traceback (most recent call last):
  File "<pyshell#77>", line 1, in <module>
    a.copy(1,2)
TypeError: list.copy() takes no arguments (2 given)
>>> a.copy(1)
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    a.copy(1)
TypeError: list.copy() takes no arguments (1 given)
>>> a.copy()
['finger', 'rat', 'unicorn', 'block']
>>> 
>>> 
>>> #clear()
>>> a=['grok','gemini','chatgpt','meta','claude']
>>> a.clear()
>>> a
[]
>>> 
>>> 
>>> a=['phone','laptop','pc','tablet']
>>> len(a)
4
>>> a='phone'
>>> len(a)
5
>>> a=['phone']
>>> len(a)
1
