# diff between 

# return x   # Returns a single value x

def square(a):
    return a*a
print(square(5))            # 25

#  return x,y       # Returns multiple values (x and y) as a tuple.
def calculate(x,y):
    return x+y, x-y
print(calculate(10,5))       # (15,10)

#  return        # Returns nothing explicitly. python returns None.

def fun():
    print("Hello")
    return
print(fun())