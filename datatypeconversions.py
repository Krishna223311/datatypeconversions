Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#data type conversions
int(8)
8
int(2.3)
2
int("hy")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int("hy")
ValueError: invalid literal for int() with base 10: 'hy'
int(2+3j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(2+3j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
#float
float(2)
2.0
float(2.5)
2.5
float("str")
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    float("str")
ValueError: could not convert string to float: 'str'
flaot(2+9j)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    flaot(2+9j)
NameError: name 'flaot' is not defined. Did you mean: 'float'?
float(True)
1.0
float(False)
0.0
#str
str(2)
'2'
>>> str(2.6)
'2.6'
>>> str("hy")
'hy'
>>> str(2+3j)
'(2+3j)'
>>> str(True)
'True'
>>> str(False)
'False'
>>> #complex
>>> complex(2)
(2+0j)
>>> complex(2.5)
(2.5+0j)
>>> complex("y")
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    complex("y")
ValueError: complex() arg is a malformed string
>>> complex(2+5j)
(2+5j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> complex(2.3)
(2.3+0j)
>>> #bool
>>> bool(1)
True
>>> bool(1.5)
True
>>> bool(2+4j)
True
>>> bool("str")
True
>>> bool(True)
True
>>> bool(False)
False
>>> 
...  
>>> int(5)
5
