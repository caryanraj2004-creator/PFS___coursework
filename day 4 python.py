Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#str list tuple set dict
s='python programming'
'python' in s
True
>>> 'm' in s
True
>>> 'z' in s
False
>>> 'y' not in s
False
>>> l=[1,2,3,4]
>>> 4 in l
True
>>> 5 not in l
True
>>> l in l
False
>>> 1 in l
True
>>> t=(10,20,30,40)
>>> 40 in t
True
>>> 50 not in t
True
>>> s={1,2,3}
>>> 3 in s
True
>>> 5 not in s
True
>>> d={1:10,2:20,3:30,4:40}
>>> l in d
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    l in d
TypeError: unhashable type: 'list'
>>> 1 in d
True
>>> 2 not in d
False
>>> 10 in d
False
>>> 4 in d
True
>>> 40 in d
False
>>> c='code'
>>> 'o' in c
True
>>> l=[1,2,3,4,5]
>>> m=[1,2,3,4,5]
l==m
True
l is m
False
id(l)
2291383063296
id(m)
2291426436480
n = l
n
[1, 2, 3, 4, 5]
l == n
True
l is n
True
id(l)
2291383063296
id(n)
2291383063296
n
[1, 2, 3, 4, 5]
n.append(10)
n
[1, 2, 3, 4, 5, 10]
l
[1, 2, 3, 4, 5, 10]
l is not m
True
l is not n
False
