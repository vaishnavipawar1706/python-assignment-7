# diff between Local and Global variable
''' Local variable means we can declared it inside the function block and 
    that can be accessible for only that function block'''

def fun():
    a = 10                  # Local variable 
    print("Hello World")
fun()
print(a)               # NameError: name 'a' is not defined

'''Global variable means we can Declared it outside of all function and 
   we can access it throughout the program.'''

a = 10                      # global variable
def fun():
    print("Hello,I am vaishnavi..")
fun()
print(a)                     # 10