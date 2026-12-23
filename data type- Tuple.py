Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #tuple
>>> a=[2,6.54,'task',5j,True,False]
>>> a=(2,6.54,'task',5j,True,False)
>>> print(a)
(2, 6.54, 'task', 5j, True, False)
>>> type(a)
<class 'tuple'>
>>> len(a)
6
>>> a.count(True)
1
>>> a.index('task')
2
a.count('task')
