Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
s='python programming'
len(s)
18
ord('p')
112
ord('o')
111
ord('1')
49
ord('*')
42
ord('17')
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    ord('17')
TypeError: ord() expected a character, but string of length 2 found
ord('7')
55
chr(55)
'7'
chr(112)
'p'
chr(100)
'd'
sorted(c)
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    sorted(c)
NameError: name 'c' is not defined
sorted(s)
[' ', 'a', 'g', 'g', 'h', 'i', 'm', 'm', 'n', 'n', 'o', 'o', 'p', 'p', 'r', 'r', 't', 'y']
max(s)
'y'
min(s)
' '
s
'python programming'
s='PythoN ProGramming'
s
'PythoN ProGramming'
s.upper()
'PYTHON PROGRAMMING'
s.lower()
'python programming'
s.captalize()
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    s.captalize()
AttributeError: 'str' object has no attribute 'captalize'. Did you mean: 'capitalize'?
s.capitalize()
'Python programming'
s.title()
'Python Programming'
s
'PythoN ProGramming'
s.swapcase()
'pYTHOn pROgRAMMING'
s.casefold()
'python programming'
s
'PythoN ProGramming'
s.center(30,'.
         
SyntaxError: unterminated string literal (detected at line 1)
s.center(30,'.')
         
'......PythoN ProGramming......'
s.ljust(30,'.')
         
'PythoN ProGramming............'
s.rjust(30,'.')
         
'............PythoN ProGramming'
s.rjust(30,' ')
         
'            PythoN ProGramming'
'12'.zfill(5)
         
'00012'
'124'.zfill(5)
         
'00124'
'123455'.zfill(5)
         
'123455'
s
         
'PythoN ProGramming'
s.find('P')
         
0
s.find('a')
         
12
s.find('g')
         
17
s.find('z')
         
-1
s.rfind('P')
         
7
s.index('P')
         
0
s.rindex('P')
         
7
s.index('z')
         
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    s.index('z')
ValueError: substring not found
s.count('P')
         
2
s.count('o')
         
2
s.count('i')
         
1
s='       python Program
         
SyntaxError: unterminated string literal (detected at line 1)
s='    python Program        '
         
s.strip()
         
'python Program'
s.lstrip()
         
'python Program        '
s.rstrip()
         
'    python Program'
s='python programming'
         
s.replace('o','*')
         
'pyth*n pr*gramming'
s.replace('m','2')
         
'python progra22ing'
s.replace("python",'java')
         
'java programming'
s.maketrans('aeiou','12345')
         
{97: 49, 101: 50, 105: 51, 111: 52, 117: 53}
s.translate(s.maketrans('aeiou','12345'))
         
'pyth4n pr4gr1mm3ng'
s="cafe ☻"
         
s.encode()
         
b'cafe \xe2\x98\xbb'
s.decode()
         
Traceback (most recent call last):
  File "<pyshell#60>", line 1, in <module>
    s.decode()
AttributeError: 'str' object has no attribute 'decode'. Did you mean: 'encode'?
s='java,c,c++,python,mysql'
         
s.split(',')
         
['java', 'c', 'c++', 'python', 'mysql']
s.split(',',2)
         
['java', 'c', 'c++,python,mysql']
s.rsplit(',',2)
         
['java,c,c++', 'python', 'mysql']
p="""multi
line
command"""
         
p.splitlines()
         
['multi', 'line', 'command']
l=['java', 'c', 'c++', 'python', 'mysql']
         
' '.join(l)
         
'java c c++ python mysql'
'-'.join(l)
         
'java-c-c++-python-mysql'
'@'.join(l)
         
'java@c@c++@python@mysql'
s
         
'java,c,c++,python,mysql'
s.partition(',')
         
('java', ',', 'c,c++,python,mysql')
s.partition('c')
         
('java,', 'c', ',c++,python,mysql')
s.rpartition('c')
         
('java,c,', 'c', '++,python,mysql')
s='operators.py'
         
s.isuper()
         
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    s.isuper()
AttributeError: 'str' object has no attribute 'isuper'. Did you mean: 'isupper'?
s.isupper()
         
False
s.lower()
         
'operators.py'
s.islower()
         
True
s.startswith('op')
         
True
s.startswith('py')
...          
False
>>> s.endswith('py')
...          
True
>>> s.istitle()
...          
False
>>> 'my_var'.isidentifier()
...          
True
>>> 'my@var'.isidentifier()
...          
False
>>> 'my_@ar'.isidentifier()
...          
False
>>> a='23456789'
...          
>>> a
...          
'23456789'
>>> a.isdecimal()
...          
True
>>> a.isdigit()
...          
True
>>> a.isnumeric()
...          
True
>>> a
...          
'23456789'
>>> a.isalpha()
...          
False
>>> a.isalnum()
...          
True
>>> a.isspace()
...          
False
>>> '    '.isspace()
...          
True
