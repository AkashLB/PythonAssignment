import sys

a = 10
b = 10.5
c = "Python"
d = [10, 20, 30]

print("Integer Size:", sys.getsizeof(a))
print("Float Size:", sys.getsizeof(b))
print("String Size:", sys.getsizeof(c))
print("List Size:", sys.getsizeof(d))