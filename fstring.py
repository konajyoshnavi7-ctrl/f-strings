Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #dotformat
>>> a="hello"
>>> b="doremon"
>>> print("hello",a+b)
hello hellodoremon
>>> print("hello",a+" "+b)
hello hello doremon
>>> print("hello {}{}".format(a,b))
hello hellodoremon
>>> print("hello {} {}".format(a,b))
hello hello doremon
>>> print("hello {} {}".format(a,b).title())
Hello Hello Doremon
>>> j="jonh"
>>> h="henry"
>>> print(f"hello {j}{h}")
hello jonhhenry
>>> print(f"hello {j} {h}")
hello jonh henry
>>> print(f"hello {j} hello {h}")
hello jonh hello henry
