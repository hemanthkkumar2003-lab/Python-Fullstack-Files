Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets
a={12,12.34,'string',4j,True,False}
#unorder collection (semi mutable)
a
{False, True, 4j, 'string', 12.34, 12}
#can't insert or add same data (it doesn't allow same data)
a={1,2,3,4,1,2,}
a
{1, 2, 3, 4}

#adad
#add
#can expect where it will be added
a={10,20,30}
a.add(40)
a
{40, 10, 20, 30}
a.add(50)
a
{40, 10, 50, 20, 30}


#issubset
a={}
a={1,2,3,4,5,6}
b={3,4,5}

#here b is the sub set of a because a had all values of b,so
a.issubset(b)
False
b.issubset(b)
True


#issuperset
a={1,2,3,4,5,6}
b={3,4,5}
#here a is superset (main set).
a.issuperset(b)
True
b.issuperset(b)
True
b.issuperset(a)
False


#union
#merging of two sets
a={0,7,3,6}

b={4,7,2,1}
a.union(b)
{0, 1, 2, 3, 4, 6, 7}
a={'name1','name2'}
b={'name4','name3'}
b.union(a)
{'name3', 'name1', 'name2', 'name4'}



#intersection
#only same data will be displayed from two sets
a={1,2,3,4,5,6,7}
b={0,9,8,7,6,5,4}
a.intersection(b)
{4, 5, 6, 7}
#only same data displayed here.


#difference
#only displayed the data from a set which is not in another set
a={1,2,3,4,5,6,7}
b={0,9,8,7,6,5,4}
a.difference(b)
{1, 2, 3}
#here only a's data was displayed because we asked for a.difference of b, so it dont consider the values remaining in the b's set.


#update
#we can update the whole set with new data. we can get the previous given data.
a={1,2,3,4,5,6,7}
b={0,9,8,7,6,5,4}
a.update(b)
a
{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
a
{0, 1, 2, 3, 4, 5, 6, 7, 8, 9}
#here we can get the given set because it was updated to new on.


#symmetric_difference
#it will display only unique values or data of two sets.
a={1,2,3,4,5,6,7}
b={0,9,8,7,6,5,4}
a.symmetric_difference(b)
{0, 1, 2, 3, 8, 9}
b.symmetric_difference(a)
{0, 1, 2, 3, 8, 9}
#both are same
#same values will not be displayed.



#difference_update
#only displayed the value which is not same in another set (only from the set).
a={1,2,3,4,5,6,7}
b={0,9,8,7,6,5,4}
a.difference_update(b)
a
{1, 2, 3}
#here b's data was not displayed becaude we updated a only.

b.difference_update(a)
b
{0, 4, 5, 6, 7, 8, 9}
#a is already updated to 1,2,3 (no same elements) so all data will be displayed.


#intersection_update
#only displayed the data a set which is same in the otherset (only from that set).
a={1,2,3,4,5,6,7}
b={0,9,8,7,6,5,4}
a.intersection_update(b)
a
{4, 5, 6, 7}
#here b's data was not displayed becaude we updated a only.



b.intersection_update(a)
b
{4, 5, 6, 7}




#symmetric_difference
##symmetric_difference_update
#only displayed same data of two sets and also update.
a={1,2,3,4,5,6,7}
b={0,9,8,7,6,5,4}
a.symmetric_difference_update(b)
a
{0, 1, 2, 3, 8, 9}
#sorry unique data will be displayed and updated
#other wont be displayed.


#copy
a={1,2,3,4,5,6,7}
a.copy()
{1, 2, 3, 4, 5, 6, 7}

#pop
a={1,2,3,4,5,6,7}
a.pop()
1
a.pop()
2
#first data will be removed from the set

#remove
#to remove a particular element or data
a={1,2,3,4,5,6,7}
a.remove(4)
a
{1, 2, 3, 5, 6, 7}
#4 was removed from the set.


#dicard
#same as remove, to remove a particular data or element from the set'
a={1,2,3,4,5,6,7}
a.discard(6)
a
{1, 2, 3, 4, 5, 7}


#clear
#removes or deletes entire data in the set
a={1,2,3,4,5,6,7}
a.clear()
a
set()

#add
#is used to add the data in the list
a={1,2,3,4,5,6,7}
a.add(8)
a
{1, 2, 3, 4, 5, 6, 7, 8}


#isdisjoint
#used when two opposites are there. if any data matched it shows False, else True
a={1,2,3,4,5,6,7}
>>> b={5,6,7,8,9,0}
>>> a.isdisjoint(b)
False
>>> #here there is same data was available in two sets so,
>>> a={1,2,3,4,5,6,7}
>>> b={8,9,0}
>>> a.isdisjoint(b)
True
>>> #no same data in both sets,
>>> 
>>> 
>>> #len
>>> a={1,2,3,4,5,6,7}
>>> a.len()
Traceback (most recent call last):
  File "<pyshell#178>", line 1, in <module>
    a.len()
AttributeError: 'set' object has no attribute 'len'
>>> len(a)
7
>>> 
>>> 
>>> 
>>> 
>>> #we dont have count and index methods in set
>>> #because we dont have duplicate data to count
>>> #because the set is unorder collection so we can use indexing or index.
