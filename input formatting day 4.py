Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#int float str list tuple set dict bool
name = input()
xyz
name
'xyz'
name = input("Enter the name: ")
Enter the name: xyz
name
'xyz'
name = input("Enter the name:")
Enter the name:123464357
name
'123464357'
mark = input("Enter the mark: ")
Enter the mark: 50
mark
'50'
int(mark)
50
mark = int(input("Enter the mark:"))
Enter the mark:80
mark
80
type(mark)
<class 'int'>
price = float(input("Enter the price: "))
Enter the price: 45.56
price
45.56
names = input()
a b c d
names
'a b c d'
names = input().split(' ')
a bc dcd frger
names
['a', 'bc', 'dcd', 'frger']
>>> names = input().split()
fdghj fghj gfhj gh jk
>>> names
['fdghj', 'fghj', 'gfhj', 'gh', 'jk']
>>> marks = input().split()
1 2 3 4 5 6
>>> marks
['1', '2', '3', '4', '5', '6']
>>> map(int,input().split())
5 6 7 89
<map object at 0x000001FFA6BDBF40>
>>> marks = list(map(int,input().split()))
1 32 35 6 4 235245
>>> marks
[1, 32, 35, 6, 4, 235245]
>>> prices = list(map(float,input().split()))
99.88 234.34 789 5678 567 67
>>> prices
[99.88, 234.34, 789.0, 5678.0, 567.0, 67.0]
>>> [99.88, 234.34, 789.0, 5678.0, 567.0, 67.0]
[99.88, 234.34, 789.0, 5678.0, 567.0, 67.0]
>>> names = tuple(input().split())
sdf sdfgfs
>>> names
('sdf', 'sdfgfs')
>>> marks = tuple(map(int,input().split()))
1 3 5 6
>>> marks
(1, 3, 5, 6)
>>> prices = tuple(map(float,input().split()))
1 3 4 5
>>> prices
(1.0, 3.0, 4.0, 5.0)
>>> names = set(map(int,input().split()))
ed edf gh
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    names = set(map(int,input().split()))
ValueError: invalid literal for int() with base 10: 'ed'
>>> names = set(map(input().split()))
[23 34 56]
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    names = set(map(input().split()))
TypeError: map() must have at least two arguments.
