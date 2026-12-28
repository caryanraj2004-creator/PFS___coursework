Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a = 10
a
10
float(a)
10.0
complex(c)
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    complex(c)
NameError: name 'c' is not defined
complex(a)
(10+0j)
str(a)
'10'
list(a)
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
tuple(a)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    tuple(a)
TypeError: 'int' object is not iterable
bool(a)
True
bool(0)
False
b = 10.3
int(b)
10
complex(b)
(10.3+0j)
str(b)
'10.3'
list(b)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    list(b)
TypeError: 'float' object is not iterable
tuple(b)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    tuple(b)
TypeError: 'float' object is not iterable
set(b)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    set(b)
TypeError: 'float' object is not iterable
dict(b)
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    dict(b)
TypeError: 'float' object is not iterable
bool(b)
True
c = 10+2j
int(c)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    int(c)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
float(c)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    float(c)
TypeError: float() argument must be a string or a real number, not 'complex'
str(c)
'(10+2j)'
complex(c)
(10+2j)
bool(c)
True
set(c)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    set(c)
TypeError: 'complex' object is not iterable
dict(c)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    dict(c)
TypeError: 'complex' object is not iterable
list(c)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    list(c)
TypeError: 'complex' object is not iterable
tuple(c)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    tuple(c)
TypeError: 'complex' object is not iterable
list(s)
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    list(s)
NameError: name 's' is not defined
tuple(s)
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    tuple(s)
NameError: name 's' is not defined
list(a)
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    list(a)
TypeError: 'int' object is not iterable
list(s)
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    list(s)
NameError: name 's' is not defined
s = 'codegnan'
a = '1234'
int(a)
1234
float(a)
1234.0
list(a)
['1', '2', '3', '4']
tuple(a)
('1', '2', '3', '4')
set(a)
{'4', '2', '3', '1'}
dict(a)
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    dict(a)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
list(s)
['c', 'o', 'd', 'e', 'g', 'n', 'a', 'n']
tuple(s)
('c', 'o', 'd', 'e', 'g', 'n', 'a', 'n')
set(s)
{'n', 'd', 'o', 'c', 'e', 'a', 'g'}
dict(s)
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    dict(s)
ValueError: dictionary update sequence element #0 has length 1; 2 is required
bool(s)
True
l=[1,2,3,4,4]
int(1)
1
int(l)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    int(l)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'list'
float(l)
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    float(l)
TypeError: float() argument must be a string or a real number, not 'list'
complex(l)
Traceback (most recent call last):
  File "<pyshell#50>", line 1, in <module>
    complex(l)
TypeError: complex() first argument must be a string or a number, not 'list'
list(l)
[1, 2, 3, 4, 4]
str(l)
'[1, 2, 3, 4, 4]'
tuple(l)
(1, 2, 3, 4, 4)
bool(l)
True
t = (1,2,3,3)
int(t)
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    int(t)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'tuple'
float(t)
Traceback (most recent call last):
  File "<pyshell#57>", line 1, in <module>
    float(t)
TypeError: float() argument must be a string or a real number, not 'tuple'
set(t)
{1, 2, 3}
list(t)
[1, 2, 3, 3]
str(t)
'(1, 2, 3, 3)'
complex(t)
Traceback (most recent call last):
  File "<pyshell#61>", line 1, in <module>
    complex(t)
TypeError: complex() first argument must be a string or a number, not 'tuple'
bool(t)
True
s = {1,2,3,4,4}
s
{1, 2, 3, 4}
int(s)
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    int(s)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'set'
float(s)
Traceback (most recent call last):
  File "<pyshell#66>", line 1, in <module>
    float(s)
TypeError: float() argument must be a string or a real number, not 'set'
list(s)
[1, 2, 3, 4]
tuple(s)
(1, 2, 3, 4)
set(s)
{1, 2, 3, 4}
str(s)
'{1, 2, 3, 4}'
dict(s)
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    dict(s)
TypeError: cannot convert dictionary update sequence element #0 to a sequence
bool(s)
True
d = {1:2,2:4,3:6,4:8,5:10}
int(d)
Traceback (most recent call last):
  File "<pyshell#74>", line 1, in <module>
    int(d)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'dict'
float(d)
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    float(d)
TypeError: float() argument must be a string or a real number, not 'dict'
complex(d)
Traceback (most recent call last):
  File "<pyshell#76>", line 1, in <module>
    complex(d)
TypeError: complex() first argument must be a string or a number, not 'dict'
list(d)
[1, 2, 3, 4, 5]
str(d)
'{1: 2, 2: 4, 3: 6, 4: 8, 5: 10}'
tuple(d)
(1, 2, 3, 4, 5)
set(d)
{1, 2, 3, 4, 5}
dict(d)
{1: 2, 2: 4, 3: 6, 4: 8, 5: 10}
bool(d)
True
myvar = 10
MYVAR=10
my_var=10
my var=10
SyntaxError: invalid syntax
my.var=10
Traceback (most recent call last):
  File "<pyshell#87>", line 1, in <module>
    my.var=10
NameError: name 'my' is not defined
my=10
m=10
M=10
m
10
M=20
M
20
if=10
SyntaxError: invalid syntax
a=10
b=20
a+b
30
b-a
10
a*b
200
b/a
2.0
9/2
4.5
b//a
2
9//2
4
9%2
1
b%a
0
2**3
8
2***3
SyntaxError: invalid syntax
2*3
6
9**2
81
#< > <= >=
a<b
True
a>b
False
a<=b
True
a>=b
False
a==b
False
a!=b
True
c=10
b=20
a=30
a
30
b
20
c
10
a=b=c=10
a
10
b
10
c
10
a,b,c = 10,20,30
a
10
b
20
c
30
>>> a,b=b,a
>>> a
20
>>> b
10
>>> a
20
>>> a=a+10
>>> a
30
>>> b=b+10
>>> b
20
>>> a+=10
>>> a
40
>>> a+=20
>>> a
60
>>> a //=2
>>> a
30
>>> a *=30
>>> a
900
>>> a **=0.5
>>> a
30.0
>>> # and or not
>>> a
30.0
>>> a=10
>>> a%2==0 and a<20
True
>>> a=11
>>> a%2==0 and a<20
False
>>> a%2==0 or a<20
True
>>> a=31
>>> a%2==0 or a<20
False
>>> not a%2==0
True
>>> not a%2!=0
False
