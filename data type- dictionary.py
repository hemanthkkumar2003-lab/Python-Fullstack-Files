Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dictionary
#we use {} for dic as set, but we pass data as pairs as key and value
a={'year': 2027,'month':'jan','date':1}
print(a)
SyntaxError: multiple statements found while compiling a single statement
a={'year': 2027,'month':'jan','date':1}
print(a)
{'year': 2027, 'month': 'jan', 'date': 1}



#keys
a={'name':'motu', 'city':'purpuri nagar','no.of frnds':4}
a.keys()
dict_keys(['name', 'city', 'no.of frnds'])


#values
a.value()
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.value()
AttributeError: 'dict' object has no attribute 'value'. Did you mean: 'values'?
a.values()
dict_values(['motu', 'purpuri nagar', 4])



#items
a.items()
dict_items([('name', 'motu'), ('city', 'purpuri nagar'), ('no.of frnds', 4)])


#update
a={'name':'motu', 'city':'purpuri nagar','no.of frnds':4}
a.update({'police_name':'chingam'})
a
{'name': 'motu', 'city': 'purpuri nagar', 'no.of frnds': 4, 'police_name': 'chingam'}
#we can update multiple keys and values in the dictionary by placing keys and values using comma within thte single flower bracket.
a.update({'theif_name':'jhon the don','assistants_names':'no_1 and no_2'})
a
{'name': 'motu', 'city': 'purpuri nagar', 'no.of frnds': 4, 'police_name': 'chingam', 'theif_name': 'jhon the don', 'assistants_names': 'no_1 and no_2'}
#we can't update multiple keys and values with multiple flower brackets



#setdefault
#we can pass the keys and values normally without passing as pairs.
#we can't pass multiple keys and values
a={'name':'motu', 'city':'purpuri nagar','no.of frnds':4}
a.setdefault({'fav_food','samosa'})
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    a.setdefault({'fav_food','samosa'})
TypeError: cannot use 'set' as a dict key (unhashable type: 'set')
a.setdefault('fav_food','samosa')
'samosa'
a
{'name': 'motu', 'city': 'purpuri nagar', 'no.of frnds': 4, 'fav_food': 'samosa'}
#we shouldn't use flower brackets in setdefault.




#pop
a={'name':'motu', 'city':'purpuri nagar','no.of frnds':4}
a.pop('city')
'purpuri nagar'
a
{'name': 'motu', 'no.of frnds': 4}
#used to remove the elements by giving its key.

a.pop(4)
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    a.pop(4)
KeyError: 4


#we can't remove the elements by giving values in the pop().



#popitem
#used to remove the element without giving any keys or values in(), last element will be removed when used.
a={'name':'motu', 'city':'purpuri nagar','no.of frnds':4}
a.popitem()
('no.of frnds', 4)
a
{'name': 'motu', 'city': 'purpuri nagar'}



#get
#used to show the value inside the key by giving its key in ().
a={'name':'motu', 'city':'purpuri nagar','no.of frnds':4}
a.get('city')
'purpuri nagar'
a
{'name': 'motu', 'city': 'purpuri nagar', 'no.of frnds': 4}
#it wont update or delete any element.
a['city']
'purpuri nagar'
#we can use like this too



#copy
#it just prints the the dic.
a={'name':'motu', 'city':'purpuri nagar','no.of frnds':4}
a.copy()
{'name': 'motu', 'city': 'purpuri nagar', 'no.of frnds': 4}


#clear
#used to empty the dic.
a={'name':'motu', 'city':'purpuri nagar','no.of frnds':4}
a.clear()
a
{}



#DO'S and Don't
#we can give multiple values as single with the help of a square bracket.
a={'name':['arundhathi','pashupathi','chacha']}
a
{'name': ['arundhathi', 'pashupathi', 'chacha']}
a.keys()
dict_keys(['name'])
a.values()
dict_values([['arundhathi', 'pashupathi', 'chacha']])
>>> a.items()
dict_items([('name', ['arundhathi', 'pashupathi', 'chacha'])])
>>> a={'name':['arundhathi','pashupathi','chacha'],'citys':['gadhwal','hyderabad']}
>>> a
{'name': ['arundhathi', 'pashupathi', 'chacha'], 'citys': ['gadhwal', 'hyderabad']}
>>> 
>>> #dic doesn't allow duplicate keys, if we given duplicate keys then it will print last duplicate element and removes other or first duplicate element.
>>> a={'name':'motu', 'city':'purpuri nagar','name':'patlu'}
>>> a
{'name': 'patlu', 'city': 'purpuri nagar'}
>>> #first duplicate was not printed.
>>> #it accept if the values are duplicate(same).
>>> a={'name':'motu', 'city':'purpuri nagar','name2':'motu'}
>>> a
{'name': 'motu', 'city': 'purpuri nagar', 'name2': 'motu'}
>>> a.items()
dict_items([('name', 'motu'), ('city', 'purpuri nagar'), ('name2', 'motu')])
>>> 
>>> 
>>> #we dont have count() and index() in dic. because dic cant have duplicate and the it doesnt have an order for inder.
>>> 
>>> a={'name':'motu', 'city':'purpuri nagar','name2':'motu'}
>>> len(a)
3
